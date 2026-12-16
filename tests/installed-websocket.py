"""Opt-in stock232 WebSocket/HLS media qualification; host engines, not iPhone.

Baseline appends passive accessors to exact installed scripts. Explicit WEB-144
trials override only disposable browser configuration or warm its selected
library before Watch; installed defaults and producer/control code stay intact.
"""
import argparse,importlib.util,json,time,hashlib,base64,socket as net,http.client,threading,sys,os,faulthandler,shlex,signal
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse,parse_qs
from pathlib import Path
from playwright.sync_api import sync_playwright
from playback_measurement import target_buffered,current_socket_received,confirmed_encoder_target,retained_rate_ceiling
from installed_playback_cleanup import observe_final_state
from bounded_browser_rpc import bounded
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--run-stock232',action='store_true')
p.add_argument('--run-ubuntu225',action='store_true',help='STOCK-008: separately commissioned stock RTX2060 server')
p.add_argument('--amd-linux225',action='store_true',help='WEB-168 only: explicitly commissioned native RX5500 profile, not historical NVIDIA evidence')
p.add_argument('--run-windows226',action='store_true',help='STOCK-010: separately commissioned stock Windows RTX2060')
p.add_argument('--returned-nv172',action='store_true',help='WEB-169 only: original pinned226 RTX2060 host now172; requires explicit native/WSL selector')
p.add_argument('--run-windows185',action='store_true',help='WEB-163: separately commissioned stock native Windows Intel')
p.add_argument('--run-windows176',action='store_true',help='WEB-164: enrolled former226 native Windows RX5500 over USB NIC')
p.add_argument('--passive-quality-observer',action='store_true',help='WEB-164 WebKit experiment only: omit native quality getter, never fabricate counters')
p.add_argument('--run-wsl226',action='store_true',help='STOCK-011: separately commissioned Linux Docker in Windows WSL2')
p.add_argument('--amd-wsl176',action='store_true',help='STOCK-012/WEB-164: explicit AMD176 identity for the WSL test route, never native Windows')
p.add_argument('--native-windows-browser',action='store_true',help='WEB-162 only: compare native Windows browser networking with the unified Linux test host')
p.add_argument('--growing-media-id',type=int,default=0,help='WEB-159 only: exact owned active test recording; never cancels it')
p.add_argument('--growing-airing-id',type=int,default=0,help='Exact manually reserved airing belonging to growing-media-id')
p.add_argument('--growing-job-id',default='',help='WSL226/native185: opaque MCP-owned recording job, status only; never cancels')
p.add_argument('--growing-regression-targets',default='',help='WEB-168 exact native owned growing source only: at most three diagnostic seek targets in milliseconds')
p.add_argument('--engines',default='chromium,webkit');p.add_argument('--modes',default='websocket,hls')
for flag in ('quick','disconnect','protocol','benchmark','capture-sample','network-trace','socket-http-fallback','cold-socket-close','network-stats'):p.add_argument('--'+flag,action='store_true')
p.add_argument('--task',default='WEB-135')
p.add_argument('--strict-delivery',action='store_true',help='WEB-161: use the supported no-fallback browser preference')
p.add_argument('--deinterlace',choices=('auto','on','off'),default='auto')
p.add_argument('--deinterlace-filter',choices=('auto','yadif','bwdif'),default='auto')
p.add_argument('--hardware-encoder',choices=('auto','nvenc','vaapi','qsv','amf'),default='auto')
p.add_argument('--expect-encode-only',action='store_true',help='WSL VAAPI qualification only: require honest Software decode/filter and GPU encode')
p.add_argument('--default-delivery',action='store_true',help='WEB-147: omit player preference; require actual default HTTP TS')
p.add_argument('--producer-buffer',action='store_true',help='WEB-149: actual bounded lead, process CPU and pause/resume')
p.add_argument('--captions-off',action='store_true',help='WEB-149: qualify parser-free backpressure drain')
p.add_argument('--latency-trial',choices=('baseline','overlap','preload','after-ready','adaptive-two-segments'),default='baseline',help='Disposable exact-input browser experiment; never installed')
p.add_argument('--buffer-preset',choices=('auto','lowdelay','stable'),default='auto')
p.add_argument('--adaptive',action='store_true');p.add_argument('--video-kbps',type=int,default=2000);p.add_argument('--minimum-kbps',type=int,default=500)
p.add_argument('--inplace-test',action='store_true',help='WEB-157: existing bounded MCP rate override; no encoder restart')
p.add_argument('--remote-kbps',type=int,default=0);p.add_argument('--latency-ms',type=int,default=0);p.add_argument('--settle-seconds',type=int,default=0)
p.add_argument('--pressure-seconds',type=int,default=150,help='WEB-164: bounded diagnostic convergence budget; stable20-second output requirements are unchanged')
p.add_argument('--controller-stack-seconds',type=int,default=0,help='Explicit diagnostic only: delayed all-thread CPython stack dump; disabled during ordinary acceptance')
p.add_argument('--expect-rate',choices=('none','up','down'),default='none');p.add_argument('--expect-seek-retained',action='store_true')
p.add_argument('--recover-link',action='store_true',help='WEB-155: restore actual paced-body capacity after the constrained seek')
p.add_argument('--repeats',type=int,default=1);p.add_argument('--startup-only',action='store_true')
p.add_argument('--idle-before',type=int,default=0,help='WEB-145: real idle interval before new browser connections; never ages live cache fields')
p.add_argument('--startup-observe-seconds',type=int,default=0)
p.add_argument('--expect-steady-tail',action='store_true')
p.add_argument('--buffered-seek',action='store_true',help='Measure an ordinary stock-owned seek whose target was in the current decoder buffer')
p.add_argument('--decoder-local',action='store_true',help='WEB-146: real browser Timeline request with actual frame/producer custody; no synthetic ACK')
p.add_argument('--delay-local-ack-ms',type=int,default=0,help='WEB-146: delay one genuine completed state response; never changes its body')
p.add_argument('--reorder-seeks',action='store_true',help='WEB-146: release the older real browser request only after the newer one is accepted')
p.add_argument('--source-switch',action='store_true',help='WEB-142: verify actual new-producer pictures across two owned fixture changes')
p.add_argument('--seek-path',choices=('stock','browser'),default='stock');a=p.parse_args()
assert not a.native_windows_browser or os.name=='nt' and (a.run_stock232 and a.task=='WEB-175' or a.run_wsl226 and a.task==('WEB-164' if a.amd_wsl176 else 'WEB-162') or a.run_windows185 and a.task=='WEB-163' or a.run_windows176 and a.task=='WEB-164'),'Native browser comparison requires explicit Windows host and scoped stock232/185/176/WSL226 task'
nv172=a.returned_nv172
assert not nv172 or a.task=='WEB-169' and (a.run_windows226 or a.run_wsl226) and not a.amd_wsl176 and a.hardware_encoder=='nvenc','Returned RTX2060 requires exact WEB-169/native-or-WSL/NVENC scope'
nativeWindows=a.run_windows226 or a.run_windows185 or a.run_windows176
assert not a.amd_linux225 or a.run_ubuntu225 and a.task=='WEB-168' and a.hardware_encoder=='vaapi','Native AMD requires exact225/WEB-168/VAAPI scope'
assert not a.amd_wsl176 or a.run_wsl226 and a.hardware_encoder=='vaapi' and (a.task=='WEB-164' and not a.inplace_test or a.task=='WEB-167' and a.inplace_test),'AMD WSL requires explicit qualified VAAPI switching164 or runtime167 scope'
if sum((a.run_stock232,a.run_ubuntu225,a.run_windows226,a.run_wsl226,a.run_windows185,a.run_windows176))!=1:raise SystemExit('Select exactly one commissioned server')
if a.run_windows176 and (a.task not in ('WEB-164','WEB-166') or a.hardware_encoder!='amf'):
 raise SystemExit('Native RX5500 requires explicit WEB-164/AMF scope')
assert not a.passive_quality_observer or a.run_windows176 and a.task=='WEB-164' and a.engines=='webkit','Exact WPE observer experiment required'
if a.run_windows185 and (a.task!='WEB-163' or a.hardware_encoder!='qsv'):
 raise SystemExit('Native Intel185 requires explicit WEB-163/QSV scope')
if a.run_wsl226 and a.task not in (('WEB-169',) if nv172 else ('WEB-164','WEB-167') if a.amd_wsl176 else ('WEB-162',)):raise SystemExit('Unqualified WSL task')
assert a.hardware_encoder in ('auto','nvenc') or a.run_wsl226 and a.task in (('WEB-164','WEB-167') if a.amd_wsl176 else ('WEB-162',)) and a.hardware_encoder=='vaapi' or a.run_windows185 and a.hardware_encoder=='qsv' or a.run_windows176 and a.hardware_encoder=='amf' or a.amd_linux225,'Backend needs exact host test scope'
assert not a.expect_encode_only or a.run_wsl226 and a.hardware_encoder=='vaapi' or a.run_windows185 and a.hardware_encoder=='qsv' or a.run_windows176 and a.hardware_encoder=='amf' or a.amd_linux225,'Do not weaken other host hardware-decode validation'
if a.run_windows226 and a.task not in (('WEB-169',) if nv172 else ('WEB-159','WEB-160','WEB-161')):raise SystemExit('Unqualified Windows226 task')
assert not a.strict_delivery or (a.run_windows226 and a.task=='WEB-161' or a.run_wsl226 and a.task==('WEB-164' if a.amd_wsl176 else 'WEB-162') or a.amd_linux225) and a.modes=='websocket'
assert not (a.cold_socket_close and a.protocol),'Cold-close injection also closes protocol probes; run those gates separately'
assert not (a.disconnect and a.protocol),'Disconnect returns after fallback; protocol/EOF must run in a separate gate'
assert (a.growing_media_id==0 and a.growing_airing_id==0) or ((nv172 or a.run_windows226 and a.task=='WEB-159' or a.run_wsl226 and a.task==('WEB-164' if a.amd_wsl176 else 'WEB-162') or a.run_windows185 and a.task=='WEB-163' or a.run_windows176 and a.task=='WEB-164' or a.amd_linux225) and a.quick and not a.adaptive and not a.source_switch and a.growing_media_id>0 and a.growing_airing_id>0),'Growing source requires an exact test-owned recording and quick non-adaptive scope'
assert not a.growing_job_id or (nv172 or a.run_wsl226 or a.run_windows185 or a.run_windows176 or a.amd_linux225) and a.growing_media_id and __import__('re').fullmatch('[a-f0-9]{32}',a.growing_job_id),'Exact commissioned MCP custody required'
assert not (nv172 and a.growing_media_id) or a.growing_job_id,'Returned RTX growing tests require actual MCP job custody'
assert not (a.amd_linux225 and a.growing_media_id) or a.growing_job_id,'Native AMD growing playback requires an MCP-owned job'
assert not ((a.run_windows185 or a.run_windows176) and a.growing_media_id) or a.growing_job_id,'Native Windows growing playback requires an MCP-owned job'
if a.run_ubuntu225 and a.task not in ('WEB-155','WEB-156','WEB-157') and not a.amd_linux225:raise SystemExit('Unqualified Ubuntu225 task')
assert not a.inplace_test or ((nv172 or a.task=='WEB-157' and a.run_ubuntu225 or a.task=='WEB-160' and a.run_windows226 or a.task=='WEB-162' and a.run_wsl226 or a.task=='WEB-166' and a.run_windows176 or a.task=='WEB-167' and a.amd_wsl176 or a.amd_linux225) and a.adaptive and a.modes=='hls')
if (a.deinterlace,a.deinterlace_filter)!=('auto','auto') and not (nv172 or a.run_ubuntu225 and a.task=='WEB-156' or a.run_windows226 and a.task=='WEB-159' or a.run_wsl226 and a.task==('WEB-164' if a.amd_wsl176 else 'WEB-162') or a.run_windows185 and a.task=='WEB-163' or a.run_windows176 and a.task=='WEB-164' or a.amd_linux225):
 raise SystemExit('Explicit filter matrix requires isolated WEB-156 / Ubuntu225')
assert not a.recover_link or (a.run_ubuntu225 or nativeWindows or a.run_wsl226) and a.adaptive and a.modes=='hls' and a.remote_kbps==800 and a.expect_rate=='down'
assert a.pressure_seconds==150 or (a.run_windows176 or a.amd_wsl176) and a.task=='WEB-164' and a.adaptive and a.remote_kbps==800 and 150<a.pressure_seconds<=300,'Extended convergence observation requires the exact AMD800kbps experiment'
assert a.controller_stack_seconds in (0,120),'Explicit bounded diagnostic interval required'
assert not a.default_delivery or a.task=='WEB-147' and a.modes=='mpegts' and not a.adaptive
assert not a.producer_buffer or (a.task=='WEB-149' and not a.adaptive or
 a.amd_linux225 and a.task=='WEB-168' and a.run_ubuntu225 and a.adaptive and a.inplace_test and a.modes=='hls' and not a.remote_kbps),'Producer pacing requires the original WEB-149 gate or isolated native168 LAN rate regression'
assert not a.captions_off or a.task=='WEB-149' and a.producer_buffer and a.quick and not a.protocol
assert 250<=a.minimum_kbps<=a.video_kbps<=50000 and 0<=a.settle_seconds<=180
assert 1<=a.repeats<=4 and (a.task in ('WEB-139','WEB-142','WEB-144','WEB-145') or a.repeats==1 and not a.startup_only)
assert not a.expect_steady_tail or a.task in ('WEB-139','WEB-142','WEB-145') and a.settle_seconds>=60
assert not a.source_switch or a.task in ('WEB-142','WEB-155','WEB-159','WEB-160','WEB-161','WEB-162','WEB-163','WEB-164') or a.amd_linux225
assert a.latency_trial=='baseline' or a.task=='WEB-144' or a.task=='WEB-145' and a.latency_trial in ('after-ready','adaptive-two-segments')
assert a.startup_observe_seconds==0 or a.task=='WEB-145' and a.startup_only and 1<=a.startup_observe_seconds<=20
assert a.adaptive or a.expect_rate=='none' and not a.expect_seek_retained,'Rate assertions require actual adaptive playback'
assert a.idle_before==0 or a.task=='WEB-145' and a.startup_only and 301<=a.idle_before<=420
assert not a.decoder_local or a.task in ('WEB-146','WEB-149') and a.seek_path=='browser' and a.buffered_seek
assert a.delay_local_ack_ms==0 or a.decoder_local and 2500<=a.delay_local_ack_ms<=4000
assert not a.reorder_seeks or a.decoder_local and a.task=='WEB-146'
if a.remote_kbps:assert (a.task in ('WEB-138','WEB-139','WEB-142','WEB-145','WEB-155','WEB-159','WEB-162','WEB-163','WEB-164') or a.amd_linux225) and a.modes=='hls','Remote experiment is scoped to adaptive HLS investigation'
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration(('windows_nv172' if nativeWindows else 'windows_nv172_wsl') if nv172 else 'ubuntu_amd' if a.amd_linux225 else 'windows_amd_wsl' if a.amd_wsl176 else 'windows_amd' if a.run_windows176 else 'windows_fixed' if a.run_windows185 else 'windows_wsl' if a.run_wsl226 else 'windows_rtx' if a.run_windows226 else 'ubuntu_gpu' if a.run_ubuntu225 else 'vibe')
if a.amd_linux225:assert cfg.get('qualification_profile')=='amd-linux225' and cfg.get('server_platform')=='linux-native' and cfg['address']=='192.168.10.225','Exact commissioned native profile required'
import re,os
assert re.fullmatch(r'WEB-\d{3}',a.task)
growingRegressionTargets=[]
if a.growing_regression_targets:
 assert a.amd_linux225 and a.run_ubuntu225 and a.task=='WEB-168' and a.growing_media_id and a.growing_job_id,'Exact owned native growing regression scope required'
 assert re.fullmatch(r'[0-9]{1,8}(?:,[0-9]{1,8}){0,2}',a.growing_regression_targets)
 growingRegressionTargets=[int(v) for v in a.growing_regression_targets.split(',')]
 assert all(0<target<86400000 for target in growingRegressionTargets)
identity='da92a86446be';out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active')/a.task;out.mkdir(parents=True,exist_ok=True)
scriptInputs={name:(ROOT/'src/main/webapp/js'/name).read_bytes() for name in ('miniclient.js','miniclient-playback.js','miniclient-streaming.js','miniclient-core.js','miniclient-experience.js')}
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());report={'passed':False,'physicalPhone':False,'rows':[],'adaptive':a.adaptive,'experimentalPassiveQualityObserver':a.passive_quality_observer};owned=None;page=None;controlWorker=ThreadPoolExecutor(max_workers=2);link=None;siteOriginal=None;siteChanged=False
progressPath=out/(stamp+'-controller-progress.json')
stackFile=(out/(stamp+'-controller-stack.txt')).open('x')
if os.name!='nt':faulthandler.register(signal.SIGUSR1,file=stackFile,all_threads=True)
report['controllerStackDumpSeconds']=a.controller_stack_seconds
if a.controller_stack_seconds:faulthandler.dump_traceback_later(a.controller_stack_seconds,repeat=False,file=stackFile)
def progress(phase):
 report['controllerPhase']=phase
 progressPath.write_text(json.dumps(report,indent=2)+'\n')
report['serverIdentity']={'address':cfg['address'],'platform':cfg.get('server_platform','native-windows' if nativeWindows else 'native-linux'),'container':cfg.get('unraid_container_name')}
controlPool=None
commissionRequest=C.request # retain independent cross-server read before185's exact-host pool
if nativeWindows or a.amd_linux225 or nv172:
 from commission_control import CommissionControl
 controlPool=CommissionControl(cfg);C.request=controlPool.request
 report['controlTransport']='thread-owned keep-alive; commands never retried'
report['filterSelection']={'deinterlace':a.deinterlace,'filter':a.deinterlace_filter}
report['inputScriptHashes']={name:hashlib.sha256(raw).hexdigest() for name,raw in scriptInputs.items()}
networkPhase=threading.local();originalConnect=http.client.HTTPConnection.connect;originalResponse=http.client.HTTPConnection.getresponse
def timedConnect(connection):
 began=time.monotonic()
 try:return originalConnect(connection)
 finally:
  if hasattr(networkPhase,'record'):networkPhase.record['connectMs']=round((time.monotonic()-began)*1000)
def timedResponse(connection):
 began=time.monotonic()
 try:return originalResponse(connection)
 finally:
  if hasattr(networkPhase,'record'):networkPhase.record['headersMs']=round((time.monotonic()-began)*1000)
http.client.HTTPConnection.connect=timedConnect;http.client.HTTPConnection.getresponse=timedResponse
def call(path,values=None,**options):
 # One ordered control, not a retry. Keep Playwright's authentication/routing
 # event pump alive while stock Watch/Seek is waiting on its own media thread.
 record={'action':(values or {}).get('action',path),'startedAtMs':round(time.time()*1000)};report.setdefault('controls',[]).append(record)
 progress('control submitted '+record['action'])
 def request():
  workerBegan=time.monotonic();networkPhase.record=record
  try:return C.request(cfg,path,values,**options)
  finally:record['workerMs']=round((time.monotonic()-workerBegan)*1000);del networkPhase.record
 future=controlWorker.submit(request)
 began=time.monotonic();diagnostic=None
 while not future.done():
  if values and values.get('action')!='diagnostics.threads' and diagnostic is None and time.monotonic()-began>2:
   diagnostic=controlWorker.submit(C.request,cfg,'/v1/control',{'action':'diagnostics.threads'},mcp=True)
  if page is not None and not page.is_closed():page.wait_for_timeout(50)
  else:time.sleep(.05)
 if diagnostic is not None:
  try:record['slowCallThreads']=diagnostic.result()
  except Exception as error:record['slowCallThreadsUnavailable']=type(error).__name__
 record['elapsedMs']=round((time.monotonic()-began)*1000)
 progress('control observed '+record['action'])
 try:return future.result()
 except Exception as error:record['error']=str(error)[:250];raise

def mcp(action,**values):return call('/v1/control',{'action':action,**values},mcp=True)

def native_linux_encoder_identity(token):
 assert a.amd_linux225 and re.fullmatch('[0-9a-f]{32}',token),'Exact native225 producer required'
 import shlex
 with C.ssh(cfg) as ssh:
  prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
  lines=C.remote(ssh,prefix+'ps -eo pid,comm,args').splitlines()
  matches=[int(line.split(None,2)[0]) for line in lines if len(line.split(None,2))==3 and line.split(None,2)[1]=='ffmpeg.real' and '/'+token+'/progress.log' in line]
  assert len(matches)==1,'Exact owned native encoder child required'
  raw=C.remote(ssh,prefix+'cat /proc/'+str(matches[0])+'/stat').rsplit(')',1)[1].split()
  return {'pid':matches[0],'startTicks':raw[19]}

def observed_video_target(snapshot):
 control=page.evaluate('__vibeTestTimeline().runtimeBitrateControl') if a.amd_linux225 and a.adaptive else None
 return confirmed_encoder_target(snapshot['streamSettings'],control)

def native_linux_packet_rate(token,control):
 """Five published closed segments after the actual native acknowledgement."""
 assert a.amd_linux225 and re.fullmatch('[0-9a-f]{32}',token)
 assert control.get('available') and control.get('sameProcess') and control.get('appliedKbps',0)>0
 import shlex
 directory='/tmp/sagetv-webplayer-hls/'+token
 with C.ssh(cfg) as ssh:
  prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
  initial=C.remote(ssh,prefix+'cat '+directory+'/stream.m3u8').splitlines()
  acknowledged=set(v for v in initial if re.fullmatch(r'seg_[0-9]{5,}\.ts',v))
  deadline=time.monotonic()+25
  while True:
   playlist=C.remote(ssh,prefix+'cat '+directory+'/stream.m3u8').splitlines()
   names=[v for v in playlist if re.fullmatch(r'seg_[0-9]{5,}\.ts',v)]
   # requestId is an identity, not a timestamp. Only newly PUBLISHED segments
   # after this confirmed-ACK observation qualify; open .tmp files do not.
   eligible=[name for name in names if name not in acknowledged]
   if len(eligible)>=5:break
   assert time.monotonic()<deadline,'Five closed post-ACK native rate segments required'
   page.wait_for_timeout(500)
  packets=[]
  tool='/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe'
  for name in eligible[-5:]:
   value=json.loads(C.remote(ssh,prefix+tool+' -v error -select_streams v:0 -show_entries packet=dts_time,duration_time,size -of json '+directory+'/'+name))
   packets.extend(v for v in value['packets'] if 'dts_time' in v)
  assert packets and all(float(b['dts_time'])>=float(a['dts_time']) for a,b in zip(packets,packets[1:])),'Native packet DTS discontinuity'
  duration=float(packets[-1]['dts_time'])+float(packets[-1].get('duration_time',0))-float(packets[0]['dts_time'])
  assert duration>3
  measured=sum(int(v['size']) for v in packets)*8/duration/1000
  return {'confirmedTargetKbps':control['appliedKbps'],'measuredVideoKbps':round(measured,3),'durationSeconds':round(duration,3),'segments':eligible[-5:],'monotonicDts':True}

def growing_seek_target(requested,available):
 # A new recording can be shorter than the recorded-file120s fixture target.
 # Stock correctly clamps at its current write head; never call that a failed
 # seek or compare the clamped result to an impossible requested position.
 assert available>30000,'Growing fixture has no safe seek window'
 return min(requested,available-15000)

def test_consumer_idle(activity,allow_finished=False):
 if not a.growing_media_id:return activity.get('safeToRestart') is True
 if allow_finished and activity.get('safeToRestart') is True:
  report['growingRecordingEndedAtCleanup']=True
  return True
 # This is NOT restart-idle proof. The parent owns exactly one reservation;
 # this consumer only watches it and stops its own MiniClient at teardown.
 if activity.get('recordingCount')!=1 or activity.get('uiContextCount')!=0 or activity.get('connectedClientCount')!=0:return False
 if a.growing_job_id:
  job=mcp('recording.test',operation='status',job_id=a.growing_job_id)
  if job.get('recording') is not True or job.get('mediaFileId')!=a.growing_media_id or job.get('airingId')!=a.growing_airing_id or job.get('stopSubmitted') is not False:return False
  report['ownedGrowingRecording']={'job':job,'restartIdle':False}
  return True
 active=call('/SageTVWebPlayer/api/recordings?active=true&limit=500').get('recordings',[])
 if len(active)!=1 or active[0].get('id')!=a.growing_media_id or active[0].get('recording') is not True:return False
 reservation=call('/SageTVWebPlayer/api/guide?action=recordStatus&airingId='+str(a.growing_airing_id))
 if reservation.get('scheduled') is not True:return False
 pairs=call('/SageTVWebPlayer/api/guide?hours=1').get('airings',[])
 if not any(x.get('airingId')==a.growing_airing_id and x.get('mediaId')==a.growing_media_id and x.get('manualRecord') is True for x in pairs):return False
 report['ownedGrowingRecording']={'mediaId':a.growing_media_id,'airingId':a.growing_airing_id,'activeRecordingCount':1,'restartIdle':False}
 return True
def observe(response):
 global owned
 if '/api/miniclient' in response.url and response.request.method=='POST':
  try:
   # Do not synchronously read every background state response inside a
   # Playwright response callback. Only Start can establish the owned token.
   action=parse_qs(urlparse(response.url).query).get('action') or parse_qs(response.request.post_data or '').get('action')
   if action==['timelineSeek'] and a.task=='WEB-146':
    row.setdefault('seekResponses',[]).append({'request':parse_qs(response.request.post_data or ''),'reply':response.json()});return
   if action!=['start']:return
   data=response.json()
   if data.get('session') and data.get('clientId','').replace(':','').lower()==identity:owned=data['session'];report['ownedTestSession']=owned
  except Exception:pass
def retire():
 global owned,link
 # Retire the test browser first: an open production page legitimately
 # reconnects after a server-side Stop and can recreate its just-retired UI.
 if page is not None and not page.is_closed():page.close()
 if link:
  if report['rows']:report['rows'][-1]['remoteLink']=link.snapshot()
  link.close();link=None
 if owned:
  token=owned;owned=None
  try:call('/SageTVWebPlayer/api/miniclient',{'action':'stop','session':token})
  except RuntimeError as e:
   if not str(e).startswith('HTTP 404:'):raise
 deadline=time.monotonic()+90
 while True:
  try:
   if test_consumer_idle(call('/v1/control',{'action':'server.activity'},mcp=True),allow_finished=True):break
  except (URLError,TimeoutError) as error:
   # Retrying this read-only idle observation is not replaying Stop/Watch/Seek.
   # An unknown response is recorded, never treated as zero activity.
   report.setdefault('cleanupObservations',[]).append({'unknownActivity':True,'error':type(error).__name__})
  if time.monotonic()>deadline:raise RuntimeError('Owned teardown not independently idle')
  time.sleep(.5)
def snap(page):return page.evaluate('window.__vibeTestSnapshot()')
def arm_picture(page,target=None):
 page.evaluate('''target=>{
  const v=document.getElementById('videoPlane'),entry={old:__vibeTestSnapshot().id,start:performance.now(),firstMs:null};
  entry.phases=[];window.__vibePicture=entry;
  if(typeof v.requestVideoFrameCallback!=='function')return;
  const frame=(now,metadata)=>{
   if(window.__vibePicture!==entry)return;
   const state=__vibeTestSnapshot();
   const fileMs=(state.startSeconds+metadata.mediaTime)*1000;
   if(state.id&&(state.id!==entry.old||target!==null&&Math.abs(fileMs-target)<1000)&&state.attached&&metadata.mediaTime>0&&!v.seeking){
    entry.firstMs=performance.now()-entry.start;return;
   }
   v.requestVideoFrameCallback(frame);
  };v.requestVideoFrameCallback(frame);
 }''',target)
def picture_ms(page):return page.evaluate('()=>window.__vibePicture&&window.__vibePicture.firstMs')

def picture_phases(page):return page.evaluate('()=>window.__vibePicture&&window.__vibePicture.phases')
try:
 assert test_consumer_idle(C.activity(cfg)),'Preserve existing recordings/users'
 if a.idle_before:
  began=time.monotonic();report['realIdleInterval']={'requestedSeconds':a.idle_before,'startedAtMs':round(time.time()*1000),'observations':[]}
  while time.monotonic()-began<a.idle_before:
   time.sleep(min(30,a.idle_before-(time.monotonic()-began)))
   activity=C.activity(cfg);assert activity.get('safeToRestart'),'Idle interval interrupted by other activity; do not alter it'
   report['realIdleInterval']['observations'].append({'elapsedSeconds':round(time.monotonic()-began,1),'safeToRestart':True})
   print(json.dumps({'realIdleSeconds':round(time.monotonic()-began,1),'serverIdle':True}),flush=True)
  report['realIdleInterval']['elapsedSeconds']=round(time.monotonic()-began,1)
 if a.adaptive:
  adaptationPlugin='SageTVFFmpegPluginWinx64' if nativeWindows else 'sagetvffmpegpluginlinux'
  siteOriginal=mcp('plugin.config_get',plugin_id=adaptationPlugin,setting='stdinctrl.runtime_bitrate_control')['value'];assert siteOriginal in ('true','false')
  report['runtimeOptInOriginal']=siteOriginal;progress('site opt-in checkpoint')
  if siteOriginal=='false':
   mcp('plugin.config_set',plugin_id=adaptationPlugin,setting='stdinctrl.runtime_bitrate_control',expected='false',value='true',confirm='true');siteChanged=True
 report['capabilities']=C.request(cfg,'/SageTVWebPlayer/socket/capabilities')
 assert report['capabilities']['byteResume']
 # Real HTTP upgrade refusal, not a mocked creator/401 assertion.
 u=urlparse(cfg['web_base_url']);assert u.scheme=='http','Use a TLS-aware test connection for HTTPS'
 origin=u.scheme+'://'+u.netloc;refusals=[]
 for auth,sourceOrigin,expected in ((False,origin,401),(True,'http://other.invalid',403),(True,'null',403),(True,origin,404)):
  headers=['GET /SageTVWebPlayer/socket/'+'0'*32+'/stream.ts HTTP/1.1','Host: '+u.netloc,'Upgrade: websocket','Connection: Upgrade','Sec-WebSocket-Version: 13','Sec-WebSocket-Key: MTIzNDU2Nzg5MDEyMzQ1Ng==','Sec-WebSocket-Protocol: vibe-ts-v1','Origin: '+sourceOrigin]
  if auth:headers.append('Authorization: Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode())
  with net.create_connection((u.hostname,u.port or 80),timeout=10) as connection:
   connection.sendall(('\r\n'.join(headers)+'\r\n\r\n').encode());response=connection.recv(2048).decode('latin1');status=int(response.split(' ',2)[1]);assert status==expected,(status,expected)
  refusals.append({'authenticated':auth,'origin':'same' if sourceOrigin==origin else sourceOrigin,'status':status})
 report['upgradeRefusals']=refusals
 media={'mediaFileId':a.growing_media_id} if a.growing_media_id else mcp('media.resolve_exact_path',path='V:\\OpenSageTV_Vibe_Tests\\VibeSeekTest-1080i-MPEG2-AC3-CC.ts' if nativeWindows else '/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts');assert media.get('mediaFileId')
 with sync_playwright() as pw:
  for engine in a.engines.split(',')*a.repeats:
   assert engine in ('chromium','webkit')
   for mode in a.modes.split(','):
    assert mode in ('websocket','hls','mpegts','native','auto')
    if a.growing_media_id:
     loan=commissionRequest(C.configuration('vibe'),'/v1/control',{'action':'server.activity'},mcp=True)
     assert loan.get('ok') is True and loan.get('safeToRestart') is True and all(loan.get(key)==0 for key in ('recordingCount','uiContextCount','connectedClientCount')),'232 must remain independently idle while borrowing tuner3'
     report.setdefault('tunerLoanObservations',[]).append(loan)
    if a.remote_kbps:
     from remote_link import RemoteLink
     link=RemoteLink(cfg['web_base_url'],a.remote_kbps,a.latency_ms,commissioned_host=cfg['address'])
    chrome_executable='C:/Program Files/Google/Chrome/Application/chrome.exe' if a.native_windows_browser else '/usr/local/bin/vibe-chromium'
    browser=getattr(pw,engine).launch(headless=True,**({'proxy':{'server':link.url,'bypass':''}} if link else {}),**({'executable_path':chrome_executable,'args':['--no-sandbox']+(['--log-net-log='+str(out/(stamp+'-'+mode+'-netlog.json')),'--net-log-capture-mode=Default'] if a.network_trace else [])} if engine=='chromium' else {'env':dict(os.environ,WEBKIT_GST_ENABLE_HLS_SUPPORT='1')} if mode=='native' else {}))
    context=browser.new_context(viewport={'width':1280,'height':900},http_credentials={'username':cfg['web_username'],'password':cfg['web_password']},**({'extra_http_headers':{'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()}} if engine=='webkit' else {}),service_workers='block')
    if a.passive_quality_observer:
     context.add_init_script("Object.defineProperty(HTMLVideoElement.prototype,'getVideoPlaybackQuality',{value:undefined,configurable:true})")
    page=context.new_page();page.on('response',observe);errors=[]
    if os.name!='nt':
     # The WPE inspector can stop returning while the native media stack is
     # blocked. Playwright's JS timeout then never reaches the controller.
     # Bound observation/teardown separately; never retry a browser input.
     originalEvaluate=page.evaluate;originalWait=page.wait_for_function
     originalScreenshot=page.screenshot;originalClose=page.close
     originalTimeout=page.wait_for_timeout
     page.evaluate=lambda *args,**kw:bounded(originalEvaluate,*args,**kw)
     page.wait_for_function=lambda *args,**kw:bounded(originalWait,*args,seconds=max(15,kw.get('timeout',30000)/1000+15),**kw)
     page.screenshot=lambda *args,**kw:bounded(originalScreenshot,*args,**kw)
     page.close=lambda *args,**kw:bounded(originalClose,*args,**kw)
     page.wait_for_timeout=lambda milliseconds:bounded(originalTimeout,milliseconds,seconds=max(12,milliseconds/1000+5))
    row={'engine':engine,'mode':mode,'browserHost':'native Windows' if a.native_windows_browser else 'unified Linux','latencyTrial':a.latency_trial,'bufferPreset':a.buffer_preset,'seekPath':a.seek_path,'forcedColdSocketClose':a.cold_socket_close,'seeks':[],'sockets':[],'httpByteResumes':[],'serverFallbackRequests':0,'pageErrors':[]};report['rows'].append(row)
    def page_error(error):
     errors.append(str(error))
     row['pageErrors'].append({'message':str(error),'stack':error.stack,'observedAtMs':int(time.time()*1000)})
    page.on('pageerror',page_error)
    if a.task in ('WEB-144','WEB-145'):
     def latency_script(route):
      response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()})
      name=urlparse(route.request.url).path.rsplit('/',1)[-1];raw=response.body()
      assert response.status==200 and hashlib.sha256(raw).digest()==hashlib.sha256(scriptInputs[name]).digest(),'Installed experiment input differs from frozen run input'
      body=raw.decode('utf-8')
      if name=='miniclient-playback.js':
       if a.latency_trial=='after-ready':
        needle='const Hls = await library;';assert body.count(needle)==1
        body=body.replace(needle,needle+'\n        if(!await serverReady||!this.valid(serial))return;')
       body+='''\n;(()=>{const p=SageMiniPlayback.prototype,original=p.start;
        p.start=function(...args){const e=window.__vibePicture;if(e)e.phases.push({phase:'playbackStart',ms:performance.now()-e.start,producer:args[0].hlsSession});return original.apply(this,args);};
        if(p.prepare){const prepare=p.prepare;p.prepare=function(...args){const e=window.__vibePicture;if(e)e.phases.push({phase:'libraryPrepareHint',ms:performance.now()-e.start});return prepare.apply(this,args);};}})();'''
      elif name=='miniclient-streaming.js' and a.latency_trial=='overlap':
       body+='\n;(()=>{const original=SageMiniStreaming.mpegtsConfig;SageMiniStreaming.mpegtsConfig=function(...args){return Object.assign(original(...args),{deferLoadAfterSourceOpen:false});};})();'
      elif name=='miniclient-core.js' and a.latency_trial=='overlap':
       body+='\n;(()=>{const original=SageMiniCore.hlsConfig;SageMiniCore.hlsConfig=function(...args){return Object.assign(original(...args),{progressive:true});};})();'
      elif name=='miniclient-core.js' and a.latency_trial=='adaptive-two-segments':
       needle='if (cfg.startSegments > 0) return cfg.startSegments;';assert body.count(needle)==1
       body=body.replace(needle,needle+"\n    if(settings&&settings.adaptiveQuality&&cfg.bufferPreset==='auto')return 2;")
      route.fulfill(response=response,body=body)
     page.route('**/js/miniclient-playback.js?*',latency_script)
     page.route('**/js/miniclient-streaming.js?*',latency_script)
     page.route('**/js/miniclient-core.js?*',latency_script)
    def http_response(response):
     if '/continuous/' in response.url and '/stream.ts' in response.url:
      row['httpByteResumes'].append({'producer':urlparse(response.url).path.split('/')[-2],'requestedByte':parse_qs(urlparse(response.url).query).get('bstart',['0'])[0],'status':response.status,'byteStart':response.headers.get('x-sagetv-byte-start')})
    page.on('response',http_response)
    def requested(request):
     if request.method=='POST' and '/api/miniclient' in request.url and 'action=fallback' in request.url:row['serverFallbackRequests']+=1
    page.on('request',requested)
    def finished(request,row=row,observed_page=page):
     if observed_page.is_closed():return
     def response_for_owned_page():
      try:return request.response()
      except Exception:
       if observed_page.is_closed():return None
       raise
     if a.task in ('WEB-139','WEB-142','WEB-145') and ('/hls/' in request.url or '/api/hls' in request.url):
      response=response_for_owned_page()
      if response is None:return
      row.setdefault('mediaRequestTrace',[]).append({'kind':'status' if '/api/hls' in request.url else 'playlist' if urlparse(request.url).path.endswith('.m3u8') else 'segment','atMs':round(time.time()*1000),'timing':request.timing,'status':response.status})
     if a.task not in ('WEB-139','WEB-142','WEB-145','WEB-155') or '/api/miniclient' not in request.url:return
     action=parse_qs(urlparse(request.url).query).get('action') or parse_qs(request.post_data or '').get('action')
     if not action or action[0] not in ('bufferReport','runtimeRate','playbackState'):return
     response=response_for_owned_page()
     if response is None:return
     item={'action':action[0],'atMs':round(time.time()*1000),'timing':request.timing,'status':response.status}
     if action[0]=='bufferReport':
      posted=parse_qs(request.post_data or '')
      item['reported']={key:posted.get(key,[''])[0] for key in ('bufferMs','buffering','eligible','reportId')}
     if action[0]!='playbackState':
      try:item['reply']=response.json()
      except Exception:item['bodyUnavailable']=True
     row.setdefault('feedbackTrace',[]).append(item)
    page.on('requestfinished',finished)
    def failed(request):
     if a.task in ('WEB-139','WEB-142','WEB-145') and ('/hls/' in request.url or '/api/hls' in request.url):
      row.setdefault('mediaRequestTrace',[]).append({'kind':'status' if '/api/hls' in request.url else 'playlist' if urlparse(request.url).path.endswith('.m3u8') else 'segment','atMs':round(time.time()*1000),'timing':request.timing,'failure':request.failure})
    page.on('requestfailed',failed)
    def delivery_ok(state):
     if state['delivery']==('hls' if mode=='native' else mode):return True
     if not (a.socket_http_fallback and mode=='websocket' and state['delivery']=='mpegts' and state.get('socketHttpFallbackAttempted')):return False
     assert state['streamSettings']['requested']['player']=='websocket'
     assert any(s['producer']==state['id'] for s in row['sockets']),'HTTP recovery changed the producer'
     assert row['serverFallbackRequests']==0,'Same-producer recovery called provider fallback'
     return True
    if engine=='chromium':
     cdp=context.new_cdp_session(page);cdp.send('Network.enable');row['socketHandshakes']=[]
     cdp.on('Network.webSocketCreated',lambda event:row.setdefault('socketCreatedNetwork',[]).append({'request':event['requestId']}))
     cdp.on('Network.webSocketWillSendHandshakeRequest',lambda event:row.setdefault('socketHandshakeSent',[]).append({'request':event['requestId'],'timestamp':event['timestamp']}))
     cdp.on('Network.webSocketHandshakeResponseReceived',lambda event:row['socketHandshakes'].append({'status':event['response']['status'],'timestamp':event['timestamp']}))
     cdp.on('Network.webSocketFrameError',lambda event:row.setdefault('socketNetworkErrors',[]).append({'error':event['errorMessage'],'timestamp':event['timestamp']}))
    if mode=='native' and not page.evaluate("!!document.createElement('video').canPlayType('application/vnd.apple.mpegurl')"):
     row.update(skipped=True,reason='Native HLS is not reported by this host browser');context.close();browser.close();continue
    def script(route):
     response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()});raw=response.body();assert hashlib.sha256(raw).hexdigest()==hashlib.sha256(scriptInputs['miniclient.js']).hexdigest(),('Installed main differs',response.status,len(raw))
     body=raw.decode('utf-8')
     before,after=body.rsplit('})();',1);route.fulfill(response=response,body=before+'window.__vibeTestSnapshot=()=>playback.snapshot();window.__vibeTestLogs=()=>logs;window.__vibeTestTimeline=()=>timeline.state;window.__vibeTestTimelineRequest=target=>timeline.request(target);window.__vibeTestCanLocal=()=>bufferedCaptionsOff();window.__vibeTestLocalProposal=target=>({proposal:playback.bufferedProposal(timeline.state,target,bufferedCaptionsOff()),frame:playback.presentedFrame,remote:playback.remotePlaybackActive()});window.__vibeTestNetwork=()=>networkRateSampler.last;window.__vibeTestWarm=mode=>mode==="hls"?loadHlsJs():loadMpegtsJs();window.__vibeTestCaptionState=()=>({authority:captionAuthority,wireSeen:captionWireStateSeen,stateSeen:sageTvCaptionStateSeen,stvState:sageTvCaptionState,stateBusy,caption:captions.snapshot(),connection:lastServerConnectionStatus});\n})();'+after)
    page.route('**/js/miniclient.js?*',script)
    if a.task in ('WEB-146','WEB-149'):
     def experience_script(route):
      response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()});raw=response.body()
      assert raw==scriptInputs['miniclient-experience.js'],'Installed experience policy differs'
      route.fulfill(response=response,body=raw)
     page.route('**/js/miniclient-experience.js?*',experience_script)
    if a.delay_local_ack_ms:
     def delay_ack(route):
      action=parse_qs(urlparse(route.request.url).query).get('action') or parse_qs(route.request.post_data or '').get('action')
      if action!=['state'] or row.get('delayedBufferedAckMs'):route.continue_();return
      response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()})
      if response.status!=200:route.fulfill(response=response);return
      value=response.json();state=value.get('playbackState') or {}
      if state.get('bufferedSeekCompleted',0)>0 and not state.get('pending'):
       row['delayedBufferedAckMs']=a.delay_local_ack_ms;time.sleep(a.delay_local_ack_ms/1000)
      route.fulfill(response=response)
     page.route('**/api/miniclient?*',delay_ack)
    def socket(ws):
     entry={'bytes':0,'frames':0,'start':None,'closed':False,'producer':urlparse(ws.url).path.split('/')[-2],'createdAtMs':round(time.time()*1000)};row['sockets'].append(entry)
     def received(payload):
      if isinstance(payload,bytes):entry['bytes']+=len(payload);entry['frames']+=1
     def sent(payload):
      if isinstance(payload,str) and payload.startswith('START '):entry.update(start=int(payload[6:]),openedAtMs=round(time.time()*1000))
     ws.on('framereceived',received);ws.on('framesent',sent);ws.on('close',lambda:entry.update(closed=True))
     ws.on('socketerror',lambda error:entry.update(error=str(error)[:300]))
    page.on('websocket',socket)
    page.add_init_script("window.__vibeTestSockets=[];window.__vibeSocketCloseEvents=[];window.__failNextSocket=false;window.__coldSocketClose="+str(a.cold_socket_close).lower()+";const Socket=window.WebSocket;window.WebSocket=class extends Socket{constructor(...args){super(...args);__vibeTestSockets.push(this);this.addEventListener('close',e=>{if(__vibeSocketCloseEvents.length<64)__vibeSocketCloseEvents.push({code:e.code,reason:e.reason,clean:e.wasClean,atMs:Date.now(),producer:new URL(this.url).pathname.split('/').at(-2)})});if(__coldSocketClose)setTimeout(()=>this.close(4000,'owned cold connection test'),0);this.addEventListener('open',()=>{if(__failNextSocket){__failNextSocket=false;this.close(4000,'owned test disconnect');}});}};")
    page.add_init_script("localStorage.setItem('sagetvWebMiniClientId','DA92A86446BE');localStorage.setItem('sagetvWebCaptionAuthority.v1',JSON.stringify("+json.dumps({'mode':'off' if a.captions_off else 'stv'})+"));localStorage.setItem('sagetvWebStreaming.v1',JSON.stringify("+json.dumps({**({} if a.default_delivery else {'player':mode}),'videoMode':'transcode','encoder':a.hardware_encoder,'videoKbps':a.video_kbps,'resolution':'480','deinterlace':a.deinterlace,'deinterlaceFilter':a.deinterlace_filter,'allowFallback':not a.strict_delivery,'runtimeBitrateControl':a.adaptive,**({'subtitleMode':'off'} if a.decoder_local else {})})+"));localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify("+json.dumps({'showStats':a.network_stats,'showStatsInfo':False,'mute':True,'maxBufferSeconds':30,'bufferPreset':a.buffer_preset,'adaptiveQuality':a.adaptive,'adaptiveMinimumKbps':a.minimum_kbps})+"));")
    try:
     page.goto(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/miniclient.html?_vibeReload=web135',wait_until='domcontentloaded')
     page.wait_for_function("connectionStatus.textContent.toLowerCase().startsWith('connected')",timeout=45000)
     deadline=time.monotonic()+30
     while identity not in mcp('ui.list').get('contexts',[]):
      assert time.monotonic()<deadline;page.wait_for_timeout(200)
     page.wait_for_timeout(1500)
     if a.run_windows176 and a.task=='WEB-166':row['homeBeforeWatch']=mcp('ui.command',context=identity,command='Home')
     if not a.growing_media_id:mcp('media.clear_watched',media_id=media['mediaFileId'],confirm='true')
     if a.task=='WEB-144' and a.latency_trial=='preload':
      warming=time.monotonic();page.evaluate('mode=>__vibeTestWarm(mode)',mode);row['explicitBeforeWatchLibraryWarmMs']=round((time.monotonic()-warming)*1000)
     arm_picture(page);began=time.monotonic();assert mcp('media.watch',context=identity,media_id=media['mediaFileId'],wait_ms=0).get('ok')
     row['watchControlMs']=round((time.monotonic()-began)*1000)
     page.wait_for_function('videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused',timeout=90000)
     if a.run_windows176 and a.task=='WEB-166':row['fullscreenAfterWatch']=mcp('ui.command',context=identity,command='Full Screen On')
     state=snap(page);row['startupWallMs']=round((time.monotonic()-began)*1000);row['firstPictureWallMs']=picture_ms(page);row['firstFrameMs']=state['firstFrameMs'];row['actual']=state['delivery'];row['workerRequested']=state['workerRequested'];row['startupTiming']=state['startupTiming'];row['browserEngine']=state['browserEngine']
     if a.task in ('WEB-144','WEB-145'):
      row['picturePhases']=picture_phases(page)
      row['vendorResources']=page.evaluate('()=>performance.getEntriesByType("resource").filter(x=>x.name.includes("/vendor/")).map(x=>({file:new URL(x.name).pathname.split("/").slice(-2).join("/"),durationMs:x.duration,transferSize:x.transferSize}))')
     row['producerTiming']={k:state['status'].get(k) for k in ('sourceProbeMs','sourceProbeCacheHit','firstSegmentMs','producerAgeMs','encoder','hardwareDecode','hardwareFilters','startupPhases','hardwareProbeCacheHit','hardwareProbeRetried')}
     if a.run_ubuntu225 or nativeWindows or a.run_wsl226:
      expectedCodec='h264_amf' if a.run_windows176 else 'h264_qsv' if a.run_windows185 else 'h264_vaapi' if a.hardware_encoder=='vaapi' else 'h264_nvenc'
      assert row['producerTiming']['encoder']==expectedCodec,row['producerTiming']
      assert row['producerTiming']['hardwareDecode'] is (not a.expect_encode_only),row['producerTiming']
      expectedGpuFilters=not a.run_windows176 and not a.expect_encode_only and not(a.deinterlace!='off' and a.deinterlace_filter!='auto')
      assert row['producerTiming']['hardwareFilters'] is expectedGpuFilters,row['producerTiming']
      if nv172 or a.task=='WEB-156' or a.run_wsl226 or a.run_windows185 or a.run_windows176 or a.amd_linux225:
       row['filterSelection']={'deinterlace':a.deinterlace,'filter':a.deinterlace_filter,'expectedGpuFilters':expectedGpuFilters}
       if nv172 and nativeWindows:
        from windows_encoder_evidence import WindowsEncoderEvidence
        with WindowsEncoderEvidence(ROOT,state['id'],'windows_nv172') as observer:row['filterProcessCommands']=[observer.process()['command']]
       elif a.run_windows185 or a.run_windows176:
        from windows_encoder_evidence import WindowsEncoderEvidence
        with WindowsEncoderEvidence(ROOT,state['id'],'windows_amd' if a.run_windows176 else 'windows_fixed') as observer:
         row['filterProcessCommands']=[observer.process()['command']]
         row['nativeGpuEngines']=observer.gpu_engines185()
        adapters=json.loads((out/'native-adapters.json').read_text())
        assert adapters['server']==('192.168.10.176' if a.run_windows176 else '192.168.10.185') and 0<=time.time()-adapters['observedEpochSeconds']<10800,'Fresh exact-host DXGI observation required'
        luids=set()
        for gpuEngine in row['nativeGpuEngines']['engines']:
         match=re.search(r'luid_0x([0-9a-fA-F]+)_0x([0-9a-fA-F]+)_',gpuEngine['Name'])
         if match and 'Video' in gpuEngine['Name']:luids.add((int(match[1],16),int(match[2],16)))
        selected=[gpu for gpu in adapters['adapters'] if (gpu['luidHigh'],gpu['luidLow']) in luids]
        expectedAdapter=(0x1002,(0x7340,)) if a.run_windows176 else (0x8086,(0x4680,0x56a1))
        assert len(selected)==1 and selected[0]['vendor']==expectedAdapter[0] and selected[0]['device'] in expectedAdapter[1],'Exact process video-engine/DXGI adapter proof required'
        row['actualNativeAdapter']=selected[0]
       else:
        with C.ssh(cfg) as observer:
         processes=C.remote(observer,'docker exec '+cfg['unraid_container_name']+' ps -eo pid,ppid,args')
       if a.growing_media_id:
        selected=mcp('ui.state',context=identity)['media']
        assert selected['mediaFileId']==a.growing_media_id and selected['paths'],'Exact growing source custody required'
        assert re.fullmatch('[a-f0-9]{32}',state['id'])
        # The browser provider owns the MediaServer feeder and hardware argv;
        # MIM passthrough status is not an NVDEC/active-file oracle here.
        # Exact output session token ties its pipe-fed encoder to this source.
        row['growingProducer']={'mediaId':selected['mediaFileId'],'outputSession':state['id'],'providerOwnedFeeder':True}
        if a.amd_linux225:
         source=selected['paths'][0]
         assert source.startswith('/var/tv/') and not any(v in source for v in ('\n','\r','\x00'))
         with C.ssh(cfg) as sourceObserver:
          raw=C.remote(sourceObserver,'docker exec '+shlex.quote(cfg['unraid_container_name'])+' /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe -v error -select_streams v:0 -show_entries stream=field_order -of json '+shlex.quote(source))
         sourceFields=json.loads(raw)['streams'];assert len(sourceFields)==1
         row['sourceFieldOrder']=sourceFields[0].get('field_order','unknown')
        if not (a.run_windows185 or a.run_windows176 or nv172 and nativeWindows):row['filterProcessCommands']=[line.strip() for line in processes.splitlines() if state['id'] in line and 'ffmpeg.real ' in line and '-c:v '+expectedCodec in line]
       elif not (a.run_windows185 or a.run_windows176 or nv172 and nativeWindows):row['filterProcessCommands']=[line.strip() for line in processes.splitlines() if 'ffmpeg.real ' in line and 'VibeSeekTest-' in line and '-c:v '+expectedCodec in line]
       assert len(row['filterProcessCommands'])==1,'Require one exact source hardware producer'
       actualCommand=row['filterProcessCommands'][0]
       if a.run_windows176:
        assert '-c:v h264_amf' in actualCommand,actualCommand
        if a.expect_encode_only:assert '-hwaccel ' not in actualCommand,actualCommand
        else:assert '-hwaccel d3d11va' in actualCommand or '-hwaccel dxva2' in actualCommand,actualCommand
        if a.deinterlace=='off':assert 'yadif' not in actualCommand and 'bwdif' not in actualCommand,actualCommand
        elif a.deinterlace_filter!='auto':assert a.deinterlace_filter+'=' in actualCommand,actualCommand
       elif a.run_windows185:
        assert '-c:v h264_qsv' in actualCommand,actualCommand
        if a.expect_encode_only:assert '-hwaccel qsv' not in actualCommand,actualCommand
        if a.deinterlace=='off':assert 'yadif' not in actualCommand and 'bwdif' not in actualCommand,actualCommand
        elif a.deinterlace_filter!='auto':
         assert a.deinterlace_filter+'=' in actualCommand,actualCommand
         if not a.expect_encode_only:
          assert '-hwaccel_output_format qsv' in actualCommand and 'hwdownload,format=nv12,'+a.deinterlace_filter+'=' in actualCommand,'Loaded QSV CPU-frame bridge required'
       elif a.amd_linux225:
        assert '-c:v h264_vaapi' in actualCommand and '/dev/dri/renderD129' in actualCommand,actualCommand
        assert ('-hwaccel vaapi' in actualCommand) is (not a.expect_encode_only),actualCommand
        if a.deinterlace=='off':assert 'yadif' not in actualCommand and 'bwdif' not in actualCommand and 'deinterlace_vaapi' not in actualCommand,actualCommand
        elif a.deinterlace_filter=='auto' and not a.expect_encode_only:
         if a.deinterlace=='auto' and row.get('sourceFieldOrder')=='progressive':
          assert 'deinterlace_vaapi=' not in actualCommand,'Auto must preserve verified progressive source'
         else:assert 'deinterlace_vaapi=' in actualCommand,actualCommand
        elif a.deinterlace_filter!='auto':assert a.deinterlace_filter+'=' in actualCommand,actualCommand
       elif a.expect_encode_only:
        assert '-refs 1' in actualCommand and '-c:v h264_vaapi' in actualCommand and 'hwupload' in actualCommand,actualCommand
       elif a.deinterlace=='off':assert 'yadif' not in actualCommand and 'bwdif' not in actualCommand,actualCommand
       elif a.deinterlace_filter=='auto':assert 'yadif_cuda=' in actualCommand,actualCommand
       else:assert a.deinterlace_filter+'=' in actualCommand and 'yadif_cuda=' not in actualCommand,actualCommand
     row['startupUnderruns']=state.get('bufferUnderruns');row['startupRequestedKbps']=(state.get('streamSettings') or {}).get('requested',{}).get('videoKbps')
     if a.idle_before:
      proof=page.evaluate("async id=>(await(await fetch('api/hls?action=status&session='+id,{cache:'no-store'})).json())",state['id'])
      assert proof['session']==state['id'] and proof['hardwareProbeCacheHit'] is True,'Matching hardware was re-probed after real idle'
      row['realIdleHardwareProof']={k:proof.get(k) for k in ('hardwareProbeCacheHit','hardwareProbeRetried','sourceProbeCacheHit','startupPhases','encoder','hardwareDecode','hardwareFilters')}
     expected='hls' if mode=='native' else mode
     assert mode=='auto' or delivery_ok(state),(state['delivery'],state['error'])
     if mode=='native':assert state['browserEngine']=='Native HLS',state['browserEngine']
     print(json.dumps({'engine':engine,'mode':mode,'startup':row['startupWallMs'],'actual':state['delivery']}),flush=True)
     if a.network_stats:
      row['networkStatistics']=[]
      for sample in range(8):
       page.wait_for_timeout(1000)
       row['networkStatistics'].append(page.evaluate('()=>({recent:__vibeTestNetwork(),observation:__vibeTestSnapshot().network.activity,text:document.querySelector("#statsGauges [data-measurement=network] small").textContent})'))
      valid=[v['recent'] for v in row['networkStatistics'] if v['recent'] and v['recent']['act'] is not None]
      assert valid and any(v['act']>0 for v in valid),'No real recent transfer observation'
      assert all(0<=v['act']<=v['peak'] and 0<=v['avg']<=v['peak']+0.01 for v in valid)
      expected_kind='bytes' if mode=='hls' else 'rate'
      assert any(v['observation']['kind']==expected_kind for v in row['networkStatistics'])
      assert all(v['observation']['kind'] in (expected_kind,'unavailable') for v in row['networkStatistics'])
      page.locator('#remoteStats').evaluate('b=>b.click()');page.wait_for_timeout(1000)
      assert page.evaluate('__vibeTestNetwork()') is None,'Hidden display must reset recent session'
      page.locator('#remoteStats').evaluate('b=>b.click()');page.wait_for_timeout(2500)
      resumed=page.evaluate('__vibeTestNetwork()')
      assert resumed is None or resumed['windowMs']<=3000,'Hidden history leaked into resumed statistics'
      if mode=='hls':assert resumed is not None,'Observable byte counter must resume'
      assert snap(page)['id']==state['id'],'Statistics toggles must not restart the producer'
     if a.task in ('WEB-139','WEB-142','WEB-145'):
      (out/(stamp+'-progress.json')).write_text(json.dumps(report,indent=2)+'\n')
      print(json.dumps({'engine':engine,'producerPhases':row['producerTiming']}),flush=True)
     if a.startup_only:
      row['startupObservations']=[]
      for sample in range(a.startup_observe_seconds):
       page.wait_for_timeout(1000);observed=snap(page)
       assert observed['id']==state['id'],'Startup observation replaced its producer'
       row['startupObservations'].append({k:observed.get(k) for k in ('localTimeSeconds','bufferUnderruns','rebuffering','ahead')})
      assert not errors,errors;row['passed']=True;continue
     row['initialSettings']=state['streamSettings'];row['rateSamples']=[]
     if a.amd_linux225 and a.remote_kbps:
      row['nativePressureEncoderBefore']=native_linux_encoder_identity(state['id'])
     if a.producer_buffer:
      page.wait_for_timeout(8000)
      import shlex
      with C.ssh(cfg) as ssh:
       name=shlex.quote(cfg['unraid_container_name'])
       processes=C.remote(ssh,'docker exec '+name+' ps -eo pid,comm,args')
       pid=next(int(line.split(None,2)[0]) for line in processes.splitlines() if len(line.split(None,2))==3 and line.split(None,2)[1]=='ffmpeg.real' and '/'+state['id']+'/progress.log' in line)
       hz=int(C.remote(ssh,'docker exec '+name+' getconf CLK_TCK').strip())
       def ticks():
        raw=C.remote(ssh,'docker exec '+name+' cat /proc/'+str(pid)+'/stat').rsplit(')',1)[1].split()
        return int(raw[11])+int(raw[12])
       before=ticks();began_cpu=time.monotonic();samples=[]
       for _ in range(12):
        page.wait_for_timeout(1000);s=snap(page);status=page.evaluate("async id=>(await(await fetch('api/hls?action=status&session='+id,{cache:'no-store'})).json())",state['id'])
        assert s['id']==state['id'] and not s['recoveries']
        if a.captions_off:assert status['captions'] is None and status['streamSettings']['requested']['captions']=='off','Caption parser unexpectedly required for flow control'
        samples.append({'time':s['localTimeSeconds'],'produced':status['hlsSeconds'],'ahead':s['ahead'],'gate':status.get('producerBuffer')})
       cpu=100*(ticks()-before)/(hz*(time.monotonic()-began_cpu))
      assert all(s['gate'] and s['gate']['feedbackSeen'] and s['gate']['targetMs']==30000 for s in samples),samples
      assert all(s['produced']-s['time']<50 for s in samples),samples
      assert samples[-1]['time']>samples[0]['time']+8,samples
      if a.amd_linux225 and a.inplace_test:
       # Native readrate1/burst6 may never reach this additional safety gate
       # on LAN. Require actual loaded feedback and its exact bound, not an
       # artificial block that would slow otherwise healthy production.
       assert all(s['gate'].get('bufferedAheadMs',-1)>=0 and
                  s['gate'].get('leadBudgetMs')==min(30000,max(6000,s['gate']['bufferedAheadMs']+6000))
                  for s in samples),samples
      else:assert samples[-1]['gate']['blockedMs']>0,samples
      row['producerFlow']={'pid':pid,'cpuCorePercent':round(cpu,2),'samples':samples}
      print(json.dumps({'engine':engine,'mode':mode,'cpuCorePercent':round(cpu,2),'lastProducerLead':round(samples[-1]['produced']-samples[-1]['time'],2)}),flush=True)
     if a.inplace_test:
      import shlex
      def controllers():return json.loads(mcp('plugin.adaptive_test',plugin_id=adaptationPlugin,operation='status')['sessions'])
      deadline=time.monotonic()+30
      while True:
       observedControllers=controllers()
       row.setdefault('inPlaceControllerObservations',[]).append(observedControllers)
       row['inPlaceControllerObservations']=row['inPlaceControllerObservations'][-32:]
       available=[v for v in observedControllers if v.get('eligible') and v.get('inPlace') and v.get('reportAgeMs',99999)<10000]
       if len(available)==1:break
       assert time.monotonic()<deadline,'No single current in-place controller';page.wait_for_timeout(500)
      selected=available[0];initial=int(selected['observedKbps']);lower=max(a.minimum_kbps,initial*3//4//50*50);upper=min(initial,lower*5//4//50*50)
      assert lower<upper<=initial
      token=snap(page)['id'];assert re.fullmatch('[0-9a-f]{32}',token)
      row['inPlace']={'producer':token,'initialKbps':initial,'changes':[]}
      if a.run_windows226 or a.run_windows176:
       from windows_encoder_evidence import WindowsEncoderEvidence
       evidence=WindowsEncoderEvidence(ROOT,token,'windows_nv172' if nv172 else 'windows_amd' if a.run_windows176 else 'windows_rtx')
      else:evidence=C.ssh(cfg)
      with evidence as ssh:
       prefix='' if a.run_windows226 or a.run_windows176 else 'docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
       def encoder_identity():
        if a.run_windows226 or a.run_windows176:return ssh.identity()
        lines=C.remote(ssh,prefix+'ps -eo pid,comm,args').splitlines()
        matches=[int(line.split(None,2)[0]) for line in lines if len(line.split(None,2))==3 and line.split(None,2)[1]=='ffmpeg.real' and '/'+token+'/progress.log' in line]
        assert len(matches)==1,'Exact source-owned encoder missing'
        raw=C.remote(ssh,prefix+'cat /proc/'+str(matches[0])+'/stat').rsplit(')',1)[1].split()
        return {'pid':matches[0],'startTicks':raw[19]}
       owner=encoder_identity();row['inPlace']['identity']=owner
       try:
        for index,target in enumerate((lower,upper)):
         if index:page.wait_for_timeout(16000)
         # WSL diagnostics can spend seconds obtaining native PID/startTicks.
         # Read fresh eligibility AFTER those diagnostics, immediately before
         # the single override. Never retry a refused/uncertain mutation.
         eligibleDeadline=time.monotonic()+30
         while True:
          selected=next(v for v in controllers() if v['sessionId']==selected['sessionId'])
          if selected.get('eligible') and selected.get('inPlace') and selected.get('reportAgeMs',99999)<10000:break
          assert time.monotonic()<eligibleDeadline,'Current owned controller is not eligible for override'
          page.wait_for_timeout(250)
         mcp('plugin.adaptive_test',plugin_id=adaptationPlugin,operation='override',session_id=selected['sessionId'],expected_revision=str(selected['revision']),target_kbps=str(target),lease_seconds='45',confirm='true')
         deadline=time.monotonic()+25
         while True:
          current=snap(page);control=page.evaluate('()=>__vibeTestTimeline().runtimeBitrateControl')
          if control and control.get('state')=='applied' and control.get('appliedKbps')==target:break
          assert time.monotonic()<deadline,'No native RC/progress acknowledgement';page.wait_for_timeout(500)
         assert current['id']==token and encoder_identity()==owner,'Rate change replaced encoder'
         acknowledgedSegments=set()
         if a.amd_linux225:
          # One variable-GOP one-second sample is not a stable rate window.
          # Require five NEW closed segments after the native ACK; never mix
          # the old target's queued output or relax the measured-rate gate.
          acknowledgedSegments=set(C.remote(ssh,prefix+'find /tmp/sagetv-webplayer-hls/'+token+' -maxdepth 1 -name "seg_*.ts" -type f').splitlines())
         before_picture=current['timeMs'];page.wait_for_timeout(6000);after_picture=snap(page)
         assert after_picture['id']==token and after_picture['timeMs']>before_picture+3000,'No actual advancing consumer pictures'
         directory='/tmp/sagetv-webplayer-hls/'+token
         # Average several closed AMF segments: one one-second sample can
         # vary more than the bounded25% recovery step. Keep policy unchanged.
         if a.run_windows176 and a.task=='WEB-166':packets=ssh.packets(segment_count=5)
         elif a.run_windows226 or a.run_windows176:packets=ssh.packets()
         else:
          files=C.remote(ssh,prefix+'find '+directory+' -maxdepth 1 -name "seg_*.ts" -type f').splitlines()
          tool='/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe'
          if a.amd_linux225:
           windowDeadline=time.monotonic()+20
           while len(set(files)-acknowledgedSegments)<5:
            assert time.monotonic()<windowDeadline,'Five fresh post-ACK closed segments required'
            page.wait_for_timeout(500)
            files=C.remote(ssh,prefix+'find '+directory+' -maxdepth 1 -name "seg_*.ts" -type f').splitlines()
           segments=sorted(set(files)-acknowledgedSegments)[-5:]
           packets=[]
           for segment in segments:
            packets.extend(json.loads(C.remote(ssh,prefix+tool+' -v error -select_streams v:0 -show_entries packet=pts_time,dts_time,duration_time,size -of json '+shlex.quote(segment)))['packets'])
           dts=[float(v['dts_time']) for v in packets]
           assert all(b>a for a,b in zip(dts,dts[1:])),'Measured output DTS discontinuity'
           row['inPlace'].setdefault('measurementWindows',[]).append({'targetKbps':target,'segments':segments,'packetCount':len(packets),'nativeAckBeforeWindow':True,'monotonicDts':True})
          else:
           segment=sorted(files)[-2] # retain historical sampling oracle
           packets=json.loads(C.remote(ssh,prefix+tool+' -v error -select_streams v:0 -show_entries packet=pts_time,duration_time,size -of json '+shlex.quote(segment)))['packets']
         duration=max(float(v['pts_time'])+float(v.get('duration_time',0)) for v in packets)-min(float(v['pts_time']) for v in packets)
         measured=sum(int(v['size']) for v in packets)*8/1000/duration
         assert target*.6<measured<target*1.4,('Actual encoded rate outside target',target,measured)
         row['inPlace']['changes'].append({'targetKbps':target,'measuredVideoKbps':round(measured,3),'identity':encoder_identity(),'control':control,'consumerAdvancedMs':after_picture['timeMs']-before_picture})
         print(json.dumps({'engine':engine,'inPlaceKbps':target,'measuredKbps':round(measured,3),'sameEncoder':True}),flush=True)
       finally:
        current=next((v for v in controllers() if v['sessionId']==selected['sessionId']),None)
        if current:mcp('plugin.adaptive_test',plugin_id=adaptationPlugin,operation='clear',session_id=current['sessionId'],expected_revision=str(current['revision']),confirm='true')
      changes=row['inPlace']['changes'];assert len(changes)==2 and changes[1]['measuredVideoKbps']>changes[0]['measuredVideoKbps']*1.1
     for sample in range(a.settle_seconds):
      current=snap(page);row['rateSamples'].append({'time':current['localTimeSeconds'],'ahead':current['ahead'],'producer':current['id'],'target':page.evaluate('()=>window.__vibeTestTimeline().runtimeBitrateControl'),**({'atMs':round(time.time()*1000),'state':current,'timeline':page.evaluate('()=>window.__vibeTestTimeline()')} if a.task in ('WEB-139','WEB-142','WEB-145') else {})})
      if a.run_ubuntu225 or nativeWindows or a.run_wsl226:
       row['rateSamples'][-1]['targetKbps']=(current.get('streamSettings') or {}).get('effective',{}).get('videoTargetKbps')
       status=current.get('status') or {}
       if status.get('encoder'):
        assert status['encoder']==expectedCodec and status.get('hardwareDecode') is (not a.expect_encode_only) and status.get('hardwareFilters') is expectedGpuFilters,'Adaptation silently changed the qualified hardware path'
      if sample%5==0:
       (out/(stamp+'-progress.json')).write_text(json.dumps(report,indent=2)+'\n')
       print(json.dumps({'engine':engine,'settleSample':sample,'position':current['localTimeSeconds'],'ahead':current['ahead']}),flush=True)
      page.wait_for_timeout(1000)
     if (a.run_ubuntu225 or nativeWindows or a.run_wsl226) and a.remote_kbps:
      row['pressureObservationBudgetSeconds']=a.pressure_seconds
      row['pressureStableSamples']=[];deadline=time.monotonic()+a.pressure_seconds
      while True:
       current=snap(page);row['pressureStableSamples'].append({'atMs':round(time.time()*1000),'timeMs':current['timeMs'],'producer':current['id'],'ahead':current['ahead'],'rebuffering':current['rebuffering'],'underruns':current['bufferUnderruns'],'targetKbps':observed_video_target(current)})
       tail=row['pressureStableSamples'][-20:]
       if len(tail)==20:
        elapsed=(tail[-1]['atMs']-tail[0]['atMs'])/1000
        stable=len({x['producer'] for x in tail})==1 and all(not x['rebuffering'] and x['ahead']>.1 for x in tail) and tail[-1]['underruns']==tail[0]['underruns'] and tail[-1]['timeMs']-tail[0]['timeMs']>=(elapsed-1.5)*1000
        if stable:
         row['pressureStableRateKbps']=tail[-1]['targetKbps'];break
       assert time.monotonic()<deadline,'Constrained browser playback did not reach a stable advancing20-second window'
       page.wait_for_timeout(1000)
     if a.run_ubuntu225 and a.settle_seconds and mode=='mpegts':
      import shlex
      with C.ssh(cfg) as ssh:
       token=snap(page)['id'];assert re.fullmatch('[0-9a-f]{32}',token)
       directory='/tmp/sagetv-webplayer-hls/'+token
       prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
       tool='/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe'
       row['primaryTimestampEvidence']={
        'first':json.loads(C.remote(ssh,prefix+tool+' -v error -read_intervals %+#8 -select_streams v:0 -show_entries packet=pts_time -of json '+directory+'/stream.ts')),
        'tail':json.loads(C.remote(ssh,prefix+'sh -c '+shlex.quote('tail -c 524288 '+directory+'/stream.ts | '+tool+' -v error -f mpegts -select_streams v:0 -show_entries packet=pts_time -of json pipe:0'))),
        'progress':C.remote(ssh,prefix+'tail -n 14 '+directory+'/progress.log'),
        'state':snap(page)}
     if a.expect_steady_tail:
      tail=row['rateSamples'][-20:]
      elapsed=(tail[-1]['atMs']-tail[0]['atMs'])/1000
      advanced=tail[-1]['time']-tail[0]['time']
      row['steadyTail']={'samples':len(tail),'elapsedSeconds':elapsed,'advancedSeconds':advanced,
         'underrunsBefore':tail[0]['state']['bufferUnderruns'],'underrunsAfter':tail[-1]['state']['bufferUnderruns'],
         'rebufferSamples':sum(bool(x['state']['rebuffering']) for x in tail)}
      assert advanced>=elapsed-1.5 and row['steadyTail']['underrunsBefore']==row['steadyTail']['underrunsAfter'] and row['steadyTail']['rebufferSamples']==0,'Final20-sample window still stalls'
     if a.adaptive:
      row['startupPolicy']=page.evaluate('async session=>{const r=await fetch("api/miniclient?action=playbackState&session="+session,{signal:AbortSignal.timeout(10000)});return r.json()}',owned)
      assert row['startupPolicy']['startupBitratePolicyRevision']==1
      if (a.run_ubuntu225 or nativeWindows or a.run_wsl226) and not a.inplace_test and not a.amd_linux225:
       assert mode=='hls' and not row['startupPolicy']['runtimeBitrateControl']['available'],'Unnegotiated NVIDIA control must keep honest switching'
       observedRates=row['rateSamples']+row.get('pressureStableSamples',[])
       row['switchingRates']=[int(x['targetKbps']) for x in observedRates if x.get('targetKbps')]
       assert row['switchingRates'],'No actual switching-rate observations'
       row['switchingProducers']=sorted({x['producer'] for x in observedRates if x.get('targetKbps')})
       if a.expect_rate!='none':
        seed=int(row['initialSettings']['effective']['videoTargetKbps'])
        assert max(row['switchingRates'])>seed if a.expect_rate=='up' else min(row['switchingRates'])<seed,'No actual NVIDIA bitrate switch'
        assert len(row['switchingProducers'])>1,'No real HLS producer replacement observed'
      else:assert row['startupPolicy']['runtimeBitrateControl']['available'] and row['startupPolicy']['runtimeBitrateControl']['ceilingKbps']==a.video_kbps
      if a.amd_linux225 and a.remote_kbps:
       samples=row['pressureStableSamples'];seed=int(row['initialSettings']['effective']['videoTargetKbps'])
       assert samples and all(x['producer']==state['id'] for x in samples),'Native pressure adjustment replaced producer'
       if a.expect_rate!='none':
        rates=[int(x['targetKbps']) for x in samples]
        assert min(rates)<seed if a.expect_rate=='down' else max(rates)>seed,'No actual native automatic bitrate change'
       row['nativePressureEncoderAfter']=native_linux_encoder_identity(state['id'])
       assert row['nativePressureEncoderAfter']==row['nativePressureEncoderBefore'],'Native pressure adjustment replaced encoder'
       row['nativePressurePackets']=native_linux_packet_rate(state['id'],row['startupPolicy']['runtimeBitrateControl'])
       assert row['nativePressurePackets']['measuredVideoKbps']<seed*.9,'Native acknowledgement did not lower emitted packet bitrate'
      if a.expect_rate!='none' and not (a.run_ubuntu225 or nativeWindows or a.run_wsl226):
       assert len({x['producer'] for x in row['rateSamples']})==1,'Automatic recovery replaced producer'
       rates=[x['target'].get('appliedKbps',0) for x in row['rateSamples'] if x.get('target') and x['target'].get('available')]
       seed=int(row['initialSettings']['requested']['videoKbps'])
       assert rates and (max(rates)>seed if a.expect_rate=='up' else min(rates)<seed),'No actual automatic '+a.expect_rate+' adjustment observed'
     if mode=='websocket':
      assert row['sockets']
      if state['delivery']=='websocket':assert current_socket_received(row['sockets'],state['id']),'Current producer has no observed WebSocket media bytes/frames'
      else:assert state['socketHttpFallbackAttempted']
     initial=snap(page)['timeMs'];page.wait_for_timeout(1000 if a.benchmark else 6000);assert snap(page)['timeMs']>initial+(300 if a.benchmark else 3000),'Actual file clock failed to advance; decoder-relative time resets on a real quality switch'
     if a.disconnect and mode=='websocket':
      # Close real browser sockets, not a fabricated error or fallback callback.
      row['beforeDisconnectMs']=page.evaluate("()=>{const open=__vibeTestSockets.filter(s=>s.readyState===1);if(open.length)open.forEach(s=>s.close(4000,'owned test disconnect'));else{__failNextSocket=true;videoPlane.currentTime=Math.max(videoPlane.currentTime,videoPlane.buffered.end(videoPlane.buffered.length-1)-3);}return __vibeTestSnapshot().timeMs}")
      page.wait_for_function("()=>{const s=__vibeTestSnapshot();return s.delivery==='hls'&&s.attached&&s.localTimeSeconds>1&&s.element.videoWidth>0&&!s.element.paused}",timeout=60000)
      row['afterFallbackMs']=snap(page)['timeMs'];assert abs(row['afterFallbackMs']-row['beforeDisconnectMs'])<15000
      row['realSocketCloseHlsFallback']=True;assert not errors,errors;row['passed']=True
      continue
     targets=[120000] if a.quick and not a.benchmark else [120000,30000,180000]
     if growingRegressionTargets:targets=growingRegressionTargets
     if a.buffered_seek:
      page.wait_for_function('()=>__vibeTestSnapshot().ahead>16',timeout=45000)
      targets.insert(0,int(snap(page)['timeMs'])+10000)
     if a.decoder_local:
      row['captionOffReply']=mcp('captions.set',context=identity,state='off');assert row['captionOffReply'].get('ok')
      page.wait_for_function('()=>__vibeTestCanLocal()&&__vibeTestTimeline().bufferedSeekRevision===1',timeout=15000)
      # Supported stock UI controls can take seconds. Select the local target
      # AFTER that ordered control, not ten seconds ahead of an obsolete clock.
      page.wait_for_function('()=>__vibeTestSnapshot().ahead>16',timeout=45000)
      targets[0]=int(snap(page)['timeMs'])+10000
     for target in targets:
      if a.growing_media_id:
       native=mcp('ui.state',context=identity)
       available=int(native['seekEndMs'])-int(native['seekStartMs'])
       requested=target;target=growing_seek_target(requested,available)
       row.setdefault('growingSeekWindows',[]).append({'fixtureTargetMs':requested,'availableMs':available,'targetMs':target})
      beforeSeek=snap(page);wasBuffered=target_buffered(beforeSeek,target)
      if a.decoder_local:row.setdefault('beforeSeeks',[]).append({'targetMs':target,'timeline':page.evaluate('__vibeTestTimeline()'),'state':beforeSeek,'localProposal':page.evaluate('target=>__vibeTestLocalProposal(target)',target)})
      if a.buffered_seek and target==targets[0]:assert wasBuffered,'Buffered-target precondition not met'
      previous=snap(page)['id'];localExpected=a.decoder_local and target==targets[0];arm_picture(page,target if localExpected else None);began=time.monotonic()
      if a.seek_path=='stock':reply=mcp('media.seek',context=identity,target_ms=target,absolute=False)
      elif a.decoder_local:
       reply={'ok':page.evaluate('target=>__vibeTestTimelineRequest(target)',target)}
      else:
       assert owned,'Verified owned browser session required'
       reply=page.evaluate('''async ({session,target})=>{
        const state=await(await fetch('api/miniclient?action=playbackState&session='+session,{cache:'no-store'})).json();
        const body=new URLSearchParams({session,sourceGeneration:String(state.source.sourceGeneration),requestId:'web136_'+target+'_'+Date.now(),timeMs:String(target)});
        const response=await fetch('api/miniclient?action=timelineSeek',{method:'POST',body,cache:'no-store'});if(!response.ok)throw Error('Owned timeline request refused');return response.json();
       }''',{'session':owned,'target':target})
      assert reply.get('ok')
      controlMs=round((time.monotonic()-began)*1000)
      if localExpected:
       page.wait_for_function("({old,target})=>{const s=__vibeTestSnapshot(),t=__vibeTestTimeline();return s.id===old&&t.bufferedSeekCompleted>0&&!t.pending&&t.displayedPositionMs>=target&&s.timeMs>target+1000&&__vibePicture.firstMs!==null&&!s.element.paused}",arg={'old':previous,'target':target},timeout=15000)
      else:page.wait_for_function("old=>{const s=__vibeTestSnapshot();return s.id&&s.id!==old&&s.attached&&s.localTimeSeconds>1&&s.element.videoWidth>0&&!s.element.paused}",arg=previous,timeout=60000)
      state=snap(page);assert mode=='auto' or delivery_ok(state),(state['delivery'],state['error'])
      assert localExpected or abs(state['startSeconds']*1000-target)<15000,state['startSeconds']
      row['seeks'].append({'targetMs':target,'inOldDecoderBuffer':wasBuffered,'controlMs':controlMs,'wallMs':round((time.monotonic()-began)*1000),'firstPictureWallMs':picture_ms(page),'firstFrameMs':state['firstFrameMs'],'timeMs':state['timeMs'],'actual':state['delivery'],'startupTiming':state['startupTiming']})
      if a.decoder_local:row['seeks'][-1].update(sameProducer=state['id']==previous,decoderLocal=localExpected,playbackState=page.evaluate('__vibeTestTimeline()'))
      if localExpected:
       page.wait_for_function("timelinePhase.textContent.startsWith('presented')",timeout=5000)
       row['seeks'][-1]['timelinePhase']=page.locator('#timelinePhase').text_content()
       stock=mcp('ui.state',context=identity);observed=snap(page)
       row['seeks'][-1]['stockClock']={k:stock.get(k) for k in ('mediaTimeMs','rawMediaTimeMs','playbackRate')}
       row['seeks'][-1]['browserAtStockClockMs']=observed['timeMs']
       # Public GetMediaTime is AIRING/epoch-relative outside DVD. This exact
       # single-file fixture must use documented GetRawMediaTime, not an
       # invented offset or a comparison of absolute and relative clocks.
       assert isinstance(stock.get('rawMediaTimeMs'),(int,float)) and abs(stock['rawMediaTimeMs']-observed['timeMs'])<2000,'Retained decoder and public stock file clock diverged'
      if a.task in ('WEB-144','WEB-145'):row['seeks'][-1].update(picturePhases=picture_phases(page),producerTiming={k:(state.get('status') or {}).get(k) for k in ('startupPhases','hardwareProbeCacheHit','hardwareProbeRetried')})
      if a.task=='WEB-145' and (state.get('firstFrameMs') or 0)>3000:
       row['seeks'][-1]['slowFrameDiagnostic']={'state':state,'logs':page.evaluate('__vibeTestLogs()')}
      if a.task in ('WEB-139','WEB-142'):row['seeks'][-1]['producerTiming']={k:state['status'].get(k) for k in ('startupPhases','hardwareProbeCacheHit','hardwareProbeRetried')}
      if a.adaptive:row['seeks'][-1]['settings']=state['streamSettings']
      print(json.dumps({'engine':engine,'seekTargetMs':target,'seekWallMs':row['seeks'][-1]['wallMs'],'firstFrameMs':state['firstFrameMs']}),flush=True)
      if a.adaptive and a.expect_seek_retained and len(row['seeks'])==1:
       if a.amd_linux225:
        assert observed_video_target(state)<=row['pressureStableRateKbps'],'Constrained native seek raised confirmed bitrate'
       elif a.run_ubuntu225 or nativeWindows or a.run_wsl226:
        assert int(state['streamSettings']['effective']['videoTargetKbps'])<=retained_rate_ceiling(row),'Constrained seek raised NVIDIA bitrate'
       else:assert int(state['streamSettings']['requested']['videoKbps'])==row['startupPolicy']['runtimeBitrateControl']['appliedKbps'],'Healthy confirmed rate was not retained across seek'
     if a.recover_link:
      if a.amd_linux225:row['nativeRecoveryEncoderBefore']=native_linux_encoder_identity(snap(page)['id'])
      before=snap(page);safe=observed_video_target(before)
      with link.lock:link.kbps=12000;link.next=time.monotonic()
      row['capacityRestoredKbps']=12000;row['capacityRecovery']=[];deadline=time.monotonic()+150
      while True:
       current=snap(page);rate=observed_video_target(current)
       row['capacityRecovery'].append({'rateKbps':rate,'producer':current['id'],'timeMs':current['timeMs'],'ahead':current['ahead']})
       if rate>safe and current['timeMs']>before['timeMs']+5000 and not current['element']['paused']:break
       assert time.monotonic()<deadline,'No actual NVIDIA buffer-driven recovery after restoring capacity'
       page.wait_for_timeout(1000)
      if a.amd_linux225:
       row['nativeRecoveryEncoderAfter']=native_linux_encoder_identity(current['id'])
       assert row['nativeRecoveryEncoderAfter']==row['nativeRecoveryEncoderBefore'],'Native capacity recovery replaced encoder'
      row['recoveredKbps']=rate;print(json.dumps({'engine':engine,'safeKbps':safe,'recoveredKbps':rate}),flush=True)
     if a.reorder_seeks:
      held=[]
      def reorder(route):
       action=parse_qs(urlparse(route.request.url).query).get('action')
       if action!=['timelineSeek'] or row.get('reorderAccepted'):route.continue_();return
       if not held:held.append(route);return
       response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()})
       value=response.json();assert response.ok and value.get('ok'),'Newer request was not accepted'
       row['reorderAccepted']=value;held.pop().continue_();route.fulfill(response=response)
      page.route('**/api/miniclient?action=timelineSeek',reorder)
      old=snap(page)['id'];arm_picture(page)
      outcome=page.evaluate('()=>Promise.all([__vibeTestTimelineRequest(300000),__vibeTestTimelineRequest(240000)])')
      assert outcome==[False,True],outcome
      page.wait_for_function("old=>{const s=__vibeTestSnapshot();return s.id!==old&&s.attached&&s.timeMs>241000&&s.timeMs<245000&&!s.element.paused}",arg=old,timeout=45000)
      page.wait_for_function("timelinePhase.textContent.startsWith('presented')",timeout=5000)
      row['reorderedSeek']={'olderRefused':True,'newerAccepted':True,'actualMs':snap(page)['timeMs'],'firstPictureWallMs':picture_ms(page),'state':page.evaluate('__vibeTestTimeline()')}
      page.unroute('**/api/miniclient?action=timelineSeek',reorder)
     if not a.quick and not a.benchmark or a.protocol:
      assert mcp('captions.set',context=identity,state='CC1').get('ok')
      page.wait_for_function("localCaptions.textContent.trim().length>0",timeout=20000)
      row['cea608VisibleAfterSeek']=True
      print(json.dumps({'engine':engine,'captionsAfterSeek':True}),flush=True)
      # Fill/lazy abort/resume must retain the same producer and byte offsets.
      deadline=time.monotonic()+60
      # Existing in-place QSV is deliberately readrate1/burst6 so new rate
      # changes affect forthcoming bytes, not minutes already encoded. Do not
      # demand a30s reserve from that unchanged responsive producer policy.
      goal=5 if a.adaptive else 25;minimum=4 if a.adaptive else 20
      while snap(page)['ahead']<goal and time.monotonic()<deadline:page.wait_for_timeout(1000)
      state=snap(page);row['reserveSeconds']=state['ahead'];row['reserveMinimumSeconds']=minimum
      if a.amd_wsl176 and mode=='mpegts' and state['ahead']<minimum:
       # Read only this exact owned producer's temporary encoded output. The
       # encoder progress clock can include its auxiliary compressed caption
       # output; neither advertised duration nor actual pictures prove these
       # two clocks agree. Preserve failure and bounded real-packet evidence.
       source=state['id'];assert re.fullmatch('[a-f0-9]{32}',source)
       import shlex
       path='/tmp/sagetv-webplayer-hls/'+source+'/stream.ts'
       with C.ssh(cfg) as observer:
        raw=C.remote(observer,'docker exec '+shlex.quote(cfg['unraid_container_name'])+' timeout 15 /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe -v error -select_streams v:0 -show_packets -show_entries packet=pts_time -of json '+shlex.quote(path))
       pts=[float(v['pts_time']) for v in json.loads(raw)['packets'] if 'pts_time' in v]
       row['reservePacketEvidence']={'producer':source,'firstPtsSeconds':min(pts),'lastPtsSeconds':max(pts),'videoPacketCount':len(pts),'encodedSpanMs':round((max(pts)-min(pts))*1000),'progressMs':round(state['status']['hlsSeconds']*1000),'browserLocalMs':state['timeMs']-state['status']['startSeconds']*1000,'aheadMs':round(state['ahead']*1000)}
      assert state['ahead']>=minimum
      source=state['id'];assert mcp('media.control',context=identity,operation='pause').get('ok');page.wait_for_timeout(3000)
      if a.producer_buffer:
       def paused_produced():return page.evaluate("async id=>(await(await fetch('api/hls?action=status&session='+id,{cache:'no-store'})).json()).hlsSeconds",source)
       before_pause=paused_produced();page.wait_for_timeout(5000);row['pausedProducedDelta']=paused_produced()-before_pause
       assert row['pausedProducedDelta']<6,row['pausedProducedDelta']
      assert snap(page)['element']['paused']
      if mode=='websocket' and a.protocol:
       page.wait_for_function("async()=>{const c=await(await fetch('socket/capabilities',{cache:'no-store'})).json();return c.activeSockets===0&&c.activeWriters===0}",timeout=20000)
       row['protocolBounds']=page.evaluate("""async id=>{
        const url=__vibeTestSockets.findLast(s=>s.url.includes('/'+id+'/')).url;
        async function probe(control){return new Promise((resolve,reject)=>{
         const ws=new WebSocket(url,'vibe-ts-v1'),out={frames:0,bytes:0};
         let timer=setTimeout(()=>{ws.close();reject(Error('Protocol probe connect deadline'))},20000);
         ws.binaryType='arraybuffer';ws.onopen=()=>{clearTimeout(timer);timer=setTimeout(()=>{ws.close();reject(Error('Protocol probe credit/close deadline'))},25000);ws.send(control)};ws.onmessage=e=>{out.frames++;out.bytes+=e.data.byteLength};
         ws.onclose=e=>{clearTimeout(timer);resolve({...out,code:e.code})};ws.onerror=()=>{};
        })}
        const badAck=await probe('ACK 0'),slowConsumer=await probe('START 0');return{badAck,slowConsumer};
       }""",source)
       assert row['protocolBounds']['badAck']['code']==1008,row['protocolBounds']
       slow=row['protocolBounds']['slowConsumer'];assert slow['code']==1011 and slow['frames']==32 and slow['bytes']<=1048576,row['protocolBounds']
      assert mcp('media.control',context=identity,operation='play').get('ok');page.wait_for_timeout(14000)
      after=snap(page);assert after['id']==source and after['localTimeSeconds']>state['localTimeSeconds']+8
      assert delivery_ok(after),'Pause/resume changed requested delivery; use explicit fallback qualification instead'
      row['pauseResumeSameProducer']=True;row['afterResumeAhead']=after['ahead'];row['afterResumeDelivery']=after['delivery'];row['afterResumeProducer']=after['id']
      print(json.dumps({'engine':engine,'pauseResumeSameProducer':True,'reserveSeconds':row['reserveSeconds']}),flush=True)
      if mode=='websocket' and after['delivery']=='websocket':assert any((s['start'] or 0)>0 for s in row['sockets']),'No byte-resumed socket observed'
      row['captionOffReply']=mcp('captions.set',context=identity,state='off');assert row['captionOffReply'].get('ok')
      # A pending normal state request has a15s deadline. Observe two such
      # budgets plus the next poll; never count a naturally blank cue as Off.
      # This changes only the gate, not production polling/recovery deadlines.
      offBegan=time.monotonic()
      page.wait_for_function("__vibeTestCaptionState().stvState===0&&!localCaptions.textContent.trim()",timeout=35000)
      row['captionOffLatencyMs']=round((time.monotonic()-offBegan)*1000);row['captionOffState']=page.evaluate('__vibeTestCaptionState()');row['captionOffClears']=True
      if (mode=='websocket' or a.producer_buffer or a.task in ('WEB-163','WEB-164','WEB-168') and mode=='mpegts' or a.task in ('WEB-138','WEB-139','WEB-142','WEB-145','WEB-155','WEB-159','WEB-160','WEB-162','WEB-163','WEB-164','WEB-168') and mode=='hls') and not a.quick:
       previous=snap(page)['id'];target=int(state['durationMs'])-8000
       assert mcp('media.seek',context=identity,target_ms=target,absolute=False).get('ok')
       page.wait_for_function("old=>{const s=__vibeTestSnapshot();return s.id!==old&&s.element.videoWidth>0&&s.localTimeSeconds>.3}",arg=previous,timeout=60000)
       page.wait_for_timeout(11000);tail=snap(page)
       assert tail['timeMs']>=target and delivery_ok(tail) and tail['recoveries']==0,tail
       row['tail']={k:tail[k] for k in ('timeMs','durationMs','recoveries','delivery')};row['tail']['stockPause']=tail['paused'];row['tail']['htmlEnded']=tail['element']['ended']
     if a.capture_sample and mode=='hls':
      from urllib.request import Request,urlopen
      from urllib.parse import urljoin
      assert a.task=='WEB-136','Sample belongs to the transport experiment'
      base=cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/';prefix=base+'hls/'+snap(page)['id']+'/'
      def download(url,limit):
       assert url.startswith(prefix),'Only current owned published media'
       auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
       with urlopen(Request(url,headers={'Authorization':auth}),timeout=15) as response:data=response.read(limit+1)
       assert len(data)<=limit,'Sample bound';return data
      manifest=download(prefix+'stream.m3u8',1000000).decode();segments=[s for s in manifest.splitlines() if s and not s.startswith('#') and s.endswith('.ts')][:20]
      assert len(segments)>=8,'Need a representative encoded sample'
      sample=b''.join(download(urljoin(prefix,name),2*1024*1024) for name in segments)
      assert len(sample)<20*1024*1024
      path=out/(stamp+'-encoded-sample.ts');assert not path.exists();path.write_bytes(sample)
      row['encodedSample']={'path':str(path),'segments':len(segments),'bytes':len(sample),'sha256':hashlib.sha256(sample).hexdigest()}
     if a.source_switch:
      alternate=mcp('media.resolve_exact_path',path=r'V:\OpenSageTV_Vibe_Tests\VibeCaptionTest-1080i-CEA608-90s-2s.ts' if nativeWindows else '/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts')
      assert alternate.get('mediaFileId') and alternate['mediaFileId']!=media['mediaFileId']
      row['sourceTransitions']=[]
      for selected in (alternate,media):
       old=snap(page)['id'];mcp('media.clear_watched',media_id=selected['mediaFileId'],confirm='true');arm_picture(page);started=time.monotonic()
       assert mcp('media.watch',context=identity,media_id=selected['mediaFileId'],wait_ms=0).get('ok')
       page.wait_for_function("old=>{const s=__vibeTestSnapshot();return s.id&&s.id!==old&&s.attached&&s.localTimeSeconds>1&&s.element.videoWidth>0&&!s.element.paused}",arg=old,timeout=60000)
       fresh=snap(page);page.wait_for_timeout(2000);later=snap(page)
       assert later['id']==fresh['id'] and later['localTimeSeconds']>fresh['localTimeSeconds']+1 and delivery_ok(later),'New-source decoder failed to advance'
       assert (0<fresh['durationMs']<120000) if selected is alternate else fresh['durationMs']>800000,'Presented source duration does not match the owned fixture'
       row['sourceTransitions'].append({'mediaId':selected['mediaFileId'],'durationMs':fresh['durationMs'],'producerChanged':old!=fresh['id'],'firstPictureWallMs':picture_ms(page),'wallMs':round((time.monotonic()-started)*1000),'actual':later['delivery'],'advancedSeconds':later['localTimeSeconds']-fresh['localTimeSeconds']})
     if a.growing_media_id:
      # Cross the write head observed BEFORE this seek. Replaying an older
      # buffered section is not proof that a growing-file feeder follows data.
      native=mcp('ui.state',context=identity)
      available=int(native['seekEndMs'])-int(native['seekStartMs'])
      assert available>30000,'Growing fixture has no safe write-head window'
      target=available-12000;previous=snap(page)['id']
      reply=mcp('media.seek',context=identity,target_ms=target,absolute=False);assert reply.get('ok')
      page.wait_for_function("old=>{const s=__vibeTestSnapshot();return s.id&&s.id!==old&&s.attached&&s.element.videoWidth>0&&!s.element.paused}",arg=previous,timeout=60000)
      page.evaluate("""({edge,old})=>{window.__vibeGrowingPresented=null;const v=videoPlane;
       function frame(_now,metadata){const s=__vibeTestSnapshot(),fileMs=(s.startSeconds+metadata.mediaTime)*1000;
        if(s.id&&s.id!==old&&s.attached&&!v.paused&&Math.abs(metadata.mediaTime-v.currentTime)<.25&&fileMs>edge+3000){
         window.__vibeGrowingPresented={fileMs,localMediaTime:metadata.mediaTime,producer:s.id};return;}
        v.requestVideoFrameCallback(frame);
       }v.requestVideoFrameCallback(frame);
      }""",{'edge':available,'old':previous})
      page.wait_for_function("()=>window.__vibeGrowingPresented!==null",timeout=45000)
      after=snap(page);active=call('/SageTVWebPlayer/api/recordings?active=true&limit=500')['recordings']
      assert len(active)==1 and active[0]['id']==a.growing_media_id and active[0]['recording'] is True
      assert delivery_ok(after),'Growing delivery changed or failed'
      row['growingWriteHead']={'previousAvailableMs':available,'seekTargetMs':target,'presentedMs':after['timeMs'],'actual':after['delivery'],'crossedInitialWriteHead':True,'videoFrame':page.evaluate('window.__vibeGrowingPresented')}
     assert not errors,errors;row['errors']=errors;row['passed']=True
    except Exception as failure:
     row['failure']=str(failure)[:800]
     try:row['captionFailureDiagnostics']=page.evaluate('__vibeTestCaptionState()')
     except Exception:pass
     try:row['failureState']=snap(page);row['failureTimeline']=page.evaluate('__vibeTestTimeline()');row['logs']=page.evaluate('__vibeTestLogs()');page.screenshot(path=str(out/(stamp+'-'+engine+'-'+mode+'-failure.png')))
     except Exception:pass
     failedProducer=(row.get('failureState') or {}).get('id','')
     if re.fullmatch('[0-9a-f]{32}',failedProducer):
      try:
       # The fast startup snapshot intentionally omits command/stderr. Preserve
       # the existing full owned diagnostic before teardown retires this source.
       row['failureProducerDiagnostic']=call('/SageTVWebPlayer/api/hls?action=status&session='+failedProducer)
       if a.amd_linux225 and a.growing_media_id and mode=='hls':
        # Keep a bounded exact-owner encoded witness before normal teardown.
        # A buffered browser stall is not proof that the producer's video is valid.
        from urllib.request import Request,urlopen
        prefix=cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/hls/'+failedProducer+'/'
        auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
        def owned_bytes(name,limit):
         assert name=='stream.m3u8' or re.fullmatch(r'[A-Za-z0-9_-]+\.ts',name)
         with urlopen(Request(prefix+name,headers={'Authorization':auth}),timeout=10) as response:raw=response.read(limit+1)
         assert len(raw)<=limit,'Owned failure sample exceeded bound';return raw
        manifest=owned_bytes('stream.m3u8',1000000).decode()
        segments=[v for v in manifest.splitlines() if v and not v.startswith('#')][:4]
        assert segments
        sample=b''.join(owned_bytes(name,8*1024*1024) for name in segments)
        samplePath=out/(stamp+'-'+engine+'-growing-failure.ts');assert not samplePath.exists();samplePath.write_bytes(sample)
        row['failureEncodedSample']={'path':str(samplePath),'segments':segments,'bytes':len(sample),'sha256':hashlib.sha256(sample).hexdigest()}
      except Exception as diagnosticError:
       row['failureProducerDiagnosticUnavailable']=type(diagnosticError).__name__
     try:row['serverThreads']=mcp('diagnostics.threads')
     except Exception:pass
     raise
    finally:
     try:row['socketCloseObservations']=page.evaluate('window.__vibeSocketCloseEvents||[]')
     except Exception:pass
     retire();context.close();browser.close()
     if link:row['remoteLink']=link.snapshot();link.close();link=None
  report['passed']=True
except Exception as error:
 report['error']=str(error)[:800];raise
finally:
 originalFailure=sys.exc_info()[0] is not None
 try:
  if owned:retire()
  if link:report['remoteLinkAtFailure']=link.snapshot();link.close()
  if siteChanged:
   mcp('plugin.config_set',plugin_id=adaptationPlugin,setting='stdinctrl.runtime_bitrate_control',expected='true',value=siteOriginal,confirm='true')
  report['runtimeOptInRestored']=not siteChanged or mcp('plugin.config_get',plugin_id=adaptationPlugin,setting='stdinctrl.runtime_bitrate_control')['value']==siteOriginal
 except Exception as cleanupError:
  report['passed']=False;report.setdefault('finalizationErrors',[]).append({'stage':'ownedCleanupOrRestore','type':type(cleanupError).__name__,'message':str(cleanupError)[:400]})
 observe_final_state(report,lambda:C.activity(cfg),lambda:C.request(cfg,'/SageTVWebPlayer/socket/capabilities'),activity_check=(lambda value:test_consumer_idle(value,allow_finished=True)) if a.growing_media_id else None)
 faulthandler.cancel_dump_traceback_later()
 if os.name!='nt':faulthandler.unregister(signal.SIGUSR1)
 stackFile.close()
 path=out/(stamp+'-installed-playback.json');path.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps({'passed':report['passed'],'report':str(path)}),flush=True)
 try:controlWorker.shutdown(wait=True)
 finally:
  if controlPool:controlPool.close()
 if report.get('finalizationErrors') and not originalFailure:raise RuntimeError('Final cleanup/activity could not be verified; see retained report')
