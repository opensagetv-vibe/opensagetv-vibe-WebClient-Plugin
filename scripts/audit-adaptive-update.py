"""Read-only WEB-152 served/build/stock check; no idle or playback claim."""
import base64,hashlib,importlib.util,json,shlex,time
from pathlib import Path
from urllib.request import Request,urlopen
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
assets=['miniclient.html','sw.js','css/miniclient.css']+['js/'+n+'.js' for n in ('miniclient','miniclient-core','miniclient-input','miniclient-app','miniclient-playback','miniclient-streaming','miniclient-experience','miniclient-support','miniclient-captions','miniclient-subtitles','miniclient-dvd-spu','miniclient-caption-authority','miniclient-mobile','miniclient-cast','atsc-captions')]
headers={'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode(),'Cache-Control':'no-cache'}
r={'passed':False,'assets':{}}
for name in assets:
 with urlopen(Request(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/'+name,headers=headers),timeout=20) as f:data=f.read(4*1024*1024)
 digest=hashlib.sha256(data).hexdigest()
 local=(ROOT/'src/main/webapp'/name).read_bytes()
 if digest!=hashlib.sha256(local).hexdigest():
  print(json.dumps({'asset':name,'servedBytes':len(data),'sourceBytes':len(local),'servedSha256':digest,'sourceSha256':hashlib.sha256(local).hexdigest(),'lineEndingOnly':data.replace(b'\r\n',b'\n')==local.replace(b'\r\n',b'\n'),'servedMarkers':[line.strip() for line in data.decode('utf-8',errors='replace').splitlines() if 'web150' in line or 'web152' in line or 'Bounded replacement' in line or 'consecutive unconfirmed' in line]}))
  raise RuntimeError('Served bytes differ: '+name)
 r['assets'][name]=digest
with C.ssh(cfg) as ssh:
 container=shlex.quote(cfg['unraid_container_name'])
 r['protectedStockFiles']=C.remote(ssh,'docker exec -w /opt/sagetv/server '+container+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256').count(': OK')
 r['warSha256']=C.remote(ssh,'docker exec '+container+' sha256sum /opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war').split()[0]
 if r['protectedStockFiles']!=20 or r['warSha256']!=hashlib.sha256((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war').read_bytes()).hexdigest():raise RuntimeError('Stock/WAR mismatch')
r['activityObserved']=C.activity(cfg);r['passed']=True
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-152');out.mkdir(parents=True,exist_ok=True)
(out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-served-audit.json')).write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({'passed':True,'servedAssets':len(assets),'stockFiles':20,'warSha256':r['warSha256'],'activity':r['activityObserved']}))
