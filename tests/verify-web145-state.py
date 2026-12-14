"""Bounded read-only stock/runtime audit; no restart, playback or installation."""
import argparse,hashlib,importlib.util,json,shlex,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--readiness-owner-report');p.add_argument('--task',choices=('WEB-145','WEB-146','WEB-147','WEB-149'),default='WEB-145');a=p.parse_args()
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active')/a.task;out.mkdir(parents=True,exist_ok=True)
if a.readiness_owner_report:
 path=(ROOT/a.readiness_owner_report).resolve();assert path.is_relative_to(out.resolve()) and not path.is_symlink()
 owner=json.loads(path.read_text())['ownedTestSession']
 contexts=C.request(cfg,'/v1/control',{'action':'ui.list'},mcp=True)['contexts'];assert contexts==['da92a86446be'],'Only the owned fixture UI may be observed'
 state=C.request(cfg,'/SageTVWebPlayer/api/miniclient?action=playbackState&session='+owner);producer=state['producer']
 assert len(producer)==32 and all(c in '0123456789abcdef' for c in producer)
 import base64
 from urllib.request import Request,urlopen
 auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
 responses=[]
 for view in ('startup','full'):
  url=cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/api/hls?action=status&session='+producer+('&view=startup' if view=='startup' else '')
  with urlopen(Request(url,headers={'Authorization':auth,'Cache-Control':'no-cache'}),timeout=5) as response:
   raw=response.read(512*1024+1);assert len(raw)<=512*1024
   value=json.loads(raw);responses.append({'view':view,'bytes':len(raw),'revision':value.get('startupSnapshotRevision'),'session':value.get('session'),'cacheControl':response.headers.get('Cache-Control')})
 assert responses[0]['revision']==1 and responses[0]['bytes']<1024 and responses[0]['bytes']*4<responses[1]['bytes']
 assert responses[0]['session']==responses[1]['session']==producer
 report={'passed':True,'readOnly':True,'task':a.task,'responses':responses}
 label='readiness-payload'
else:
 baseline=json.loads((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-144/FINAL_STATE.json').read_text())['runtimeHashes']
 report={'task':a.task,'passed':False,'readOnly':True,'runtimeHashes':{}}
 with C.ssh(cfg) as ssh:
  name=shlex.quote(cfg['unraid_container_name'])
  verified=C.remote(ssh,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256');assert verified.count(': OK')==20
  report['stockFilesVerified']=20
  for path,old in baseline.items():
   assert path.startswith('/opt/sagetv/server/') and '..' not in Path(path).parts
   actual=C.remote(ssh,'docker exec '+name+' sha256sum '+shlex.quote(path)).split()[0];report['runtimeHashes'][path]=actual
   assert actual==(hashlib.sha256((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war').read_bytes()).hexdigest() if path.endswith('/SageTVWebPlayer.war') else old),path
 report['activity']=C.activity(cfg);assert report['activity']['safeToRestart']
 report['socketState']=C.request(cfg,'/SageTVWebPlayer/socket/capabilities');assert report['socketState']['activeSockets']==report['socketState']['activeWriters']==0
 report['runtimeOptIn']=C.request(cfg,'/v1/control',{'action':'plugin.config_get','plugin_id':'sagetvffmpegpluginlinux','setting':'stdinctrl.runtime_bitrate_control'},mcp=True)['value'];assert report['runtimeOptIn']=='false'
 report['installed']=C.request(cfg,'/v1/control',{'action':'plugin.inspect','plugin_id':'sagetvwebplayer'},mcp=True)
 assert report['installed']['installedVersion']==json.loads((ROOT/'BUILD_INFO.json').read_text())['development_snapshot']
 report['nonWebRuntimeHashesUnchanged']=True;report['passed']=True;label='final-state'
 if a.task=='WEB-146':
  import base64
  from urllib.request import Request,urlopen
  auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
  assets=['miniclient.html','sw.js']+['js/'+name+'.js' for name in ('miniclient','miniclient-playback','miniclient-core','miniclient-experience','miniclient-streaming','miniclient-captions','miniclient-subtitles','miniclient-input')]
  report['servedAssets']={}
  for asset in assets:
   with urlopen(Request(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/'+asset,headers={'Authorization':auth,'Cache-Control':'no-cache'}),timeout=10) as response:raw=response.read(4*1024*1024)
   digest=hashlib.sha256(raw).hexdigest();assert digest==hashlib.sha256((ROOT/'src/main/webapp'/asset).read_bytes()).hexdigest(),asset
   report['servedAssets'][asset]=digest
path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+label+'.json') if a.readiness_owner_report else ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results'/a.task/'FINAL_STATE.json'
if a.task=='WEB-146' and not a.readiness_owner_report and path.exists():
 previous=json.loads(path.read_text())
 if (previous.get('installed') or {}).get('installedVersion')!=report['installed']['installedVersion']:report['previousQualifiedState']=previous
 elif previous.get('previousQualifiedState'):report['previousQualifiedState']=previous['previousQualifiedState']
path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':True,'report':str(path),**({'responses':report['responses']} if 'responses' in report else {})}))
