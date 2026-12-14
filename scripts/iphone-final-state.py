"""Read-only phone/profile/server reconciliation, then release borrowed keeper.

No Stop/Watch/reload, input, profile rewrite or retry. Use after owned tests
have restored their profiles and decoder; preserve checkpoints on a failure.
"""
import argparse, asyncio, importlib.util, json, logging, shlex, sys, tomllib
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
BRIDGE=ROOT.parent/'ESP32-IOS-Bridge'
sys.path.insert(0,str(BRIDGE/'tools/native_inspector'))
import wireless_inspect as W
from ios_toolbox import Toolbox
from firmware_keep_awake import configure
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration()
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--checkpoint',type=Path,required=True)
a=p.parse_args()
checkpoint=a.checkpoint.resolve()
if not checkpoint.is_relative_to(((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-127')).resolve()) or not checkpoint.name.endswith('-profiles.private.json'):
    p.error('Exact current-session private transport checkpoint required')
saved=json.loads(checkpoint.read_text(encoding='utf-8'))
if saved['keys']!=['sagetvWebStreaming.v1','sagetvWebMiniClientSettings.v1','sagetvWebCaptionAuthority.v1'] or len(saved['saved'])!=3:
    raise SystemExit('Unexpected checkpoint schema; preserve it')
out=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-153/FINAL_STATE.json'
report=dict(passed=False,utc=datetime.now(timezone.utc).isoformat(),readOnlyPhone=True,inputSent=False)
original=W.evaluate
class Trigger:
    def read_text(self,**_):return '__IPHONE_FINAL_RECONCILIATION__'
async def evaluate(session,expression):
    if expression!='__IPHONE_FINAL_RECONCILIATION__':return await original(session,expression)
    checks=[]
    for key,value in zip(saved['keys'],saved['saved']):
        actual=await original(session,'localStorage.getItem('+json.dumps(key)+')')
        checks.append(dict(key=key,exact=actual==value))
    report['profiles']=checks
    report['phoneProfilesRestored']=all(row['exact'] for row in checks)
    state=await original(session,"(()=>({visible:document.visibilityState,identity:(localStorage.getItem('sagetvWebMiniClientId')||'').replace(/:/g,'').toLowerCase(),decoderReleased:!videoPlane.getAttribute('src')&&!videoPlane.srcObject&&videoPlane.readyState===0,observers:['__nativeAdapt','__phoneTransport','__phoneInput','__realDvdField','__phoneExperience','__changePhone','__iphoneGate','__vibeFieldHid','__rateField','__originalCea','__portrait079'].filter(k=>!!window[k]),playbackRevision:SageMiniPlayback.revision,viewport:[innerWidth,innerHeight]}))()")
    report['phone']=state
    if not report['phoneProfilesRestored'] or state['identity']!='123c8282e1ee' or not state['decoderReleased'] or state['observers']:
        raise RuntimeError('Final profiles/decoder/observer ownership unresolved; preserve evidence')
    return dict(exactProfiles=True,decoderReleased=True,observersRemoved=True)
W.evaluate=evaluate
args=SimpleNamespace(interface_ip='192.168.10.66',phone_ip='192.168.10.107',udid=None,page_id=None,verify_usb_disconnected=False,expression_file=Trigger(),menu_check=False,screenshot=None)
async def run():
    async def attached(rsd,data):await W.inspect(rsd,data,args)
    await W.probe(args,report,on_rsd=attached)
logging.getLogger('pymobiledevice3').setLevel(logging.CRITICAL)
box=Toolbox(tomllib.loads((BRIDGE/'config/toolbox.local.toml').read_text(encoding='utf-8')))
try:
    activity=C.activity(cfg)
    contexts=C.request(cfg,'/v1/control',dict(action='ui.list'),mcp=True).get('contexts',[])
    if activity.get('recordingCount')!=0 or activity.get('connectedClientCount')!=0 or contexts!=['123c8282e1ee']:
        raise RuntimeError('Preserve other activity; no control replay')
    asyncio.run(asyncio.wait_for(run(),60))
    with C.ssh(cfg) as ssh:
        name=shlex.quote(cfg['unraid_container_name'])
        checked=C.remote(ssh,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256')
        rows=C.remote(ssh,'docker exec '+name+' ps -eo pid,comm').splitlines()
    report['stockFilesVerified']=checked.count(': OK')
    report['encoderProcesses']=[r.strip() for r in rows if r.split() and r.split()[-1] in ('ffmpeg','ffmpeg.real','ffmpeg-mim','SageTVTranscoder')]
    report['activity']=C.activity(cfg)
    report['passed']=report['stockFilesVerified']==20 and not report['encoderProcesses'] and report['activity'].get('recordingCount')==0 and report['activity'].get('connectedClientCount')==0
except Exception as error:
    report.update(passed=False,errorType=type(error).__name__,error=str(error)[:180] if isinstance(error,RuntimeError) else 'Final observation unavailable; preserve checkpoints')
finally:
    W.evaluate=original
    try:
        report['bridge']=configure(box,False)
        report['firmwareKeeperEnabled']=report['bridge']['firmwareKeepAwakeEnabled']
        report['passed']=report['passed'] and report['firmwareKeeperEnabled'] is False and report['bridge'].get('activeInputSessions')==0
    except Exception:
        report.update(passed=False,keeperReleaseUnknown=True)
    box.close();out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(passed=report['passed'],profilesRestored=report.get('phoneProfilesRestored'),keeperEnabled=report.get('firmwareKeeperEnabled'),error=report.get('error'),report=str(out))))
raise SystemExit(0 if report['passed'] else 1)
