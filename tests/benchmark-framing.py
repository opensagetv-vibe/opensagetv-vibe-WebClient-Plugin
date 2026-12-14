"""Local paced remux/framing experiment, NOT GPU/server/physical-iPhone proof.

Reuses one bounded sample of the actual WEB-136 GPU output. Never re-encodes,
contacts arbitrary servers, changes Core or installs a production transport.
"""
import argparse,base64,hashlib,importlib.util,json,os,statistics,subprocess,threading,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request,urlopen
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1];OUT=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-136')
p=argparse.ArgumentParser();p.add_argument('--sample',required=True);p.add_argument('--repeats',type=int,default=2);p.add_argument('--engines',default='chromium,webkit');p.add_argument('--modes',default='ts,native,mse');p.add_argument('--delay-moov',action='store_true');a=p.parse_args()
sample=(ROOT/a.sample).resolve();assert sample.is_relative_to(OUT.resolve()) and sample.is_file() and not sample.is_symlink()
assert 1<=a.repeats<=3 and sample.stat().st_size<20*1024*1024
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());report={'completed':False,'delayMoov':a.delay_moov,'physicalPhone':False,'componentOnly':True,'sampleSha256':hashlib.sha256(sample.read_bytes()).hexdigest(),'runs':[]}
s=importlib.util.spec_from_file_location('c',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
vendors={}
for name,path in [('mpegts','vendor/mpegts-1.8.0/mpegts.min.js'),('hls','vendor/hlsjs/hls.min.js')]:
 auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
 with urlopen(Request(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/'+path,headers={'Authorization':auth}),timeout=20) as r:body=r.read(2*1024*1024+1)
 assert len(body)<2*1024*1024;vendors['/'+name+'.js']=body
report['vendorHashes']={k:hashlib.sha256(v).hexdigest() for k,v in vendors.items()}
HTML=b'''<!doctype html><meta charset=utf-8><video id=v muted autoplay playsinline></video><script src=/mpegts.js></script><script>
window.state={frames:0,errors:[],firstFrameMs:null};let started;
function frames(){v.requestVideoFrameCallback(()=>{state.frames++;if(state.firstFrameMs===null)state.firstFrameMs=performance.now()-started;frames()})}frames();
window.start=async(mode,fragment,probe,offset)=>{
 started=performance.now();const url='/media?mode='+mode+'&fragment='+fragment+'&probe='+probe+'&offset='+offset;
 v.onerror=()=>state.errors.push('media:'+v.error.code+':'+v.error.message);
 if(mode==='ts'){window.player=mpegts.createPlayer({type:'mpegts',url,isLive:false,hasAudio:true,hasVideo:true},{enableWorker:false,enableStashBuffer:false,lazyLoad:false});player.on(mpegts.Events.ERROR,(t,d)=>state.errors.push(t+':'+d));player.attachMediaElement(v);player.load();await player.play();}
 else if(mode==='native'){v.src=url;await v.play();}
 else {const ms=new MediaSource();v.src=URL.createObjectURL(ms);await new Promise(r=>ms.addEventListener('sourceopen',r,{once:true}));const mime='video/mp4; codecs="avc1.64001f,mp4a.40.2"';state.supported=MediaSource.isTypeSupported(mime);if(!state.supported)throw Error('muxed AV unsupported');const sb=ms.addSourceBuffer(mime),reader=(await fetch(url)).body.getReader();v.play().catch(()=>{});while(true){const chunk=await reader.read();if(chunk.done)break;sb.appendBuffer(chunk.value);await new Promise((r,j)=>{sb.addEventListener('updateend',r,{once:true});sb.addEventListener('error',j,{once:true})});}if(ms.readyState==='open')ms.endOfStream();}
};</script>'''
processes=set();lock=threading.Lock()
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  from urllib.parse import urlparse,parse_qs
  url=urlparse(self.path)
  if url.path in vendors or url.path=='/':
   body=HTML if url.path=='/' else vendors[url.path];self.send_response(200);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body);return
  if url.path!='/media':self.send_error(404);return
  q=parse_qs(url.query);mode=q['mode'][0];fragment=int(q['fragment'][0]);probe=q['probe'][0];offset=int(q['offset'][0])
  assert mode in ('ts','native','mse') and fragment in (100000,250000,500000,1000000) and probe in ('normal','short') and offset in (0,4)
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-re','-ss',str(offset),'-analyzeduration','2000000' if probe=='normal' else '250000','-probesize','4000000' if probe=='normal' else '500000','-i',str(sample),'-map','0:v:0','-map','0:a:0','-c','copy','-t','6','-avoid_negative_ts','make_zero','-flush_packets','1']
  if mode=='ts':cmd+=['-muxdelay','0','-muxpreload','0','-f','mpegts','-mpegts_flags','+resend_headers+initial_discontinuity','pipe:1']
  else:cmd+=['-bsf:a','aac_adtstoasc','-movflags','+empty_moov+default_base_moof+frag_keyframe'+('+delay_moov' if a.delay_moov else ''),'-frag_duration',str(fragment),'-f','mp4','pipe:1']
  proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE);began=time.monotonic();entry={'mode':mode,'fragmentUs':fragment,'probe':probe,'offsetSeconds':offset,'firstBytesMs':None,'bytes':0}
  with lock:processes.add(proc);report.setdefault('producers',[]).append(entry)
  try:
   self.send_response(200);self.send_header('Content-Type','video/mp2t' if mode=='ts' else 'video/mp4');self.send_header('Cache-Control','no-store');self.end_headers()
   while True:
    data=proc.stdout.read1(32768)
    if not data:break
    if entry['firstBytesMs'] is None:entry['firstBytesMs']=round((time.monotonic()-began)*1000)
    entry['bytes']+=len(data);self.wfile.write(data);self.wfile.flush()
  except (BrokenPipeError,ConnectionResetError):pass
  finally:
   if proc.poll() is None:proc.terminate()
   try:_,error=proc.communicate(timeout=3)
   except subprocess.TimeoutExpired:proc.kill();_,error=proc.communicate()
   entry['exit']=proc.returncode;entry['stderr']=error.decode(errors='replace')[-800:]
   with lock:processes.discard(proc)
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);server.daemon_threads=True
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
try:
 with sync_playwright() as pw:
  for engine in a.engines.split(','):
   assert engine in ('chromium','webkit')
   browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
   for mode,fragment,probe in [('ts',1000000,'normal'),('ts',1000000,'short'),('native',1000000,'normal'),('native',250000,'normal'),('mse',1000000,'normal'),('mse',500000,'normal'),('mse',250000,'normal'),('mse',100000,'normal')]:
    assert all(m in ('ts','native','mse') for m in a.modes.split(','))
    if mode not in a.modes.split(','):continue
    for trial in range(a.repeats):
     for offset in (0,4):
      page=browser.new_page();row={'engine':engine,'mode':mode,'fragmentUs':fragment,'probe':probe,'trial':trial+1,'offsetSeconds':offset}
      if engine=='chromium':
       session=page.context.new_cdp_session(page);session.send('Media.enable');session.on('Media.playerErrorsRaised',lambda event:row.setdefault('decoderErrors',[]).extend(event.get('errors',[])));session.on('Media.playerMessagesLogged',lambda event:row.setdefault('decoderMessages',[]).extend(event.get('messages',[])))
      page.goto('http://127.0.0.1:'+str(server.server_port))
      try:
       page.evaluate('(a)=>{start(...a).catch(e=>state.errors.push(String(e)))}',[mode,fragment,probe,offset])
       page.wait_for_function('state.frames>=3||state.errors.length',timeout=10000);row.update(page.evaluate('state'));row['passed']=row['frames']>=3 and not row['errors']
       if not row['passed']:page.wait_for_timeout(100)
      except Exception as e:row.update(passed=False,error=str(e)[:250],state=page.evaluate('state'))
      finally:page.close()
      report['runs'].append(row);(OUT/(stamp+'-framing.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(row),flush=True)
   browser.close()
 report['completed']=True
finally:
 server.shutdown();server.server_close()
 with lock:
  for proc in list(processes):proc.terminate()
 deadline=time.monotonic()+4
 while time.monotonic()<deadline:
  with lock:remaining=len(processes)
  if not remaining:break
  time.sleep(.05)
 report['activeProcessesAtEnd']=remaining
 if remaining:report['completed']=False
 (OUT/(stamp+'-framing.json')).write_text(json.dumps(report,indent=2)+'\n')
