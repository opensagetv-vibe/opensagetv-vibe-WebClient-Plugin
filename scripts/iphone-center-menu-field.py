"""One BLE hold at the observed canvas centre, away from iOS edge overlays.

No guessed HID coordinates, native activation, source change or input replay.
Uses existing paired InputOwner and live pointer feedback, not a CLI override.
"""
import argparse, asyncio, importlib.util, json, logging, sys
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1];BRIDGE=ROOT.parent/'ESP32-IOS-Bridge'
sys.path.insert(0,str(BRIDGE/'tools/native_inspector'))
import wireless_inspect as W
from field_hid import InputOwner,move_to
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration()
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--absolute',action='store_true');p.add_argument('--gear',action='store_true');options=p.parse_args()
if options.gear and not options.absolute:p.error('Gear requires the qualified absolute pointer path')
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-023')/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-center-menu.json')
report=dict(passed=False,physicalPhone=True,physicalFingerGesture=False,syntheticClick=False,inputReplayed=False)
original=W.evaluate
class Trigger:
 def read_text(self,**_):return '__CENTER_MENU_FIELD__'
async def evaluate(session,expression):
 if expression!='__CENTER_MENU_FIELD__':return await original(session,expression)
 async def ev(code):return await original(session,code)
 a=await asyncio.to_thread(C.activity,cfg)
 state=await asyncio.to_thread(C.request,cfg,'/v1/control',dict(action='ui.state',context='123c8282e1ee'),mcp=True)
 if a.get('recordingCount') or a.get('connectedClientCount') or state.get('fullyLoaded') or state.get('loading'):raise RuntimeError('Require stopped owned test phone')
 owner=InputOwner('192.168.10.113',(BRIDGE/'build/native-inspector/token.txt').read_text().strip());installed=False
 try:
  target=await ev("(()=>{if(window.__vibeFieldHid||document.visibilityState!=='visible'||remotePanel.hidden!=="+json.dumps(not options.gear)+"||videoPlane.readyState)throw Error('Require idle visible owner');const raw=localStorage.getItem('sagetvWebMiniClientSettings.v1');if(SageMiniCore.normalizeSettings(JSON.parse(raw||'{}')).osdTrigger!=='left_long')throw Error('Preserve alternate trigger');const s=window.__vibeFieldHid={point:null,events:[],raw};s.listener=e=>{if(!e.isTrusted)return;if(e.type==='pointermove')s.point={x:e.clientX,y:e.clientY};else if(s.events.length<12)s.events.push({type:e.type,target:e.target.id||''})};for(const n of ['pointermove','pointerdown','pointerup','click'])document.addEventListener(n,s.listener,true);const e=document.getElementById("+json.dumps('phoneToolsToggle' if options.gear else 'gfxCanvas')+");if(!e||e.disabled||!e.getClientRects().length)throw Error('Target unavailable');const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}})()");installed=True
  await owner.arm();report['observedCentre']=target
  if options.absolute:
   dimensions=await ev('({width:innerWidth,height:innerHeight})')
   position=dict(x=round(target['x']),y=round(target['y']),width=dimensions['width'],height=dimensions['height'])
   await owner.send('absolute',**position,click=False)
   await asyncio.sleep(.5)
   report['pointer']=await ev('window.__vibeFieldHid.point')
   point=report['pointer']
   if not point or abs(point['x']-target['x'])>4 or abs(point['y']-target['y'])>4:raise RuntimeError('Absolute pointer did not match observed canvas centre; no click sent')
   await owner.send('absolute',**position,click=True,holdMs=35 if options.gear else 750)
  else:
   report['pointer']=await move_to(owner,ev,'gfxCanvas',target)
   await owner.send('mouse',dx=0,dy=0,wheel=0,click=True,holdMs=750)
  await asyncio.sleep(1)
  report['observed']=await ev("({events:__vibeFieldHid.events,remoteOpen:!remotePanel.hidden,gearExpanded:phoneToolsToggle.getAttribute('aria-expanded'),settingsUnchanged:localStorage.getItem('sagetvWebMiniClientSettings.v1')===__vibeFieldHid.raw})")
  events=report['observed']['events']
  if not all(any(e['type']==n for e in events) for n in ('pointerdown','pointerup')) or not report['observed']['remoteOpen']:raise RuntimeError('No verified centre hold/menu delivery; no replay')
  if options.gear and report['observed']['gearExpanded']!='true':raise RuntimeError('Absolute gear did not expand tools')
  report['passed']=True
 finally:
  await owner.close()
  if installed:await ev("(()=>{const s=__vibeFieldHid;for(const n of ['pointermove','pointerdown','pointerup','click'])document.removeEventListener(n,s.listener,true);delete window.__vibeFieldHid;return true})()")
 return dict(passed=report['passed'])
W.evaluate=evaluate
args=SimpleNamespace(interface_ip='192.168.10.66',phone_ip='192.168.10.107',udid=None,page_id=None,verify_usb_disconnected=False,expression_file=Trigger(),menu_check=False,screenshot=None)
async def run():
 async def attached(rsd,data):await W.inspect(rsd,data,args)
 await W.probe(args,report,on_rsd=attached)
logging.getLogger('pymobiledevice3').setLevel(logging.CRITICAL)
try:asyncio.run(asyncio.wait_for(run(),60))
except Exception as error:report.update(passed=False,errorType=type(error).__name__,error=str(error)[:180] if isinstance(error,RuntimeError) else 'Bounded observation unavailable')
finally:
 W.evaluate=original;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(passed=report['passed'],error=report.get('error'),report=str(out))))
raise SystemExit(0 if report['passed'] else 1)
