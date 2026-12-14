"""Pinned plugin-local WebSocket libraries; never replaces host Jetty/Core."""
import hashlib,json,sys,urllib.request,shutil,zipfile,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
lock=json.loads((ROOT/'third_party/websocket-dependencies.json').read_text())
cache=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/deps/websocket'/lock['version'];cache.mkdir(parents=True,exist_ok=True)
paths=[]
for row in lock['artifacts']:
 name=row['name']+'-'+lock['version']+'.jar';path=cache/name
 if path.exists():data=path.read_bytes()
 else:
  url='https://repo.maven.apache.org/maven2/'+row['group'].replace('.','/')+'/'+row['name']+'/'+lock['version']+'/'+name
  with urllib.request.urlopen(url,timeout=30) as response:data=response.read(4*1024*1024+1)
 if len(data)>4*1024*1024 or hashlib.sha256(data).hexdigest()!=row['sha256']:raise SystemExit('Pinned dependency mismatch: '+name)
 if not path.exists():path.write_bytes(data)
 paths.append(str(path))
 if len(sys.argv)>1 and row['bundle']:
  target=Path(sys.argv[1]);target.mkdir(parents=True,exist_ok=True)
  if row['name']=='websocket-server':
   # This WAR explicitly registers WebSocketServlet. Jetty discovers SCIs
   # before applying WAR-local class visibility; don't auto-register a second
   # endpoint framework. Keep every class/license/other service byte unchanged.
   with zipfile.ZipFile(io.BytesIO(data)) as source,zipfile.ZipFile(target/name,'w') as output:
    for entry in source.infolist():
     if entry.filename=='META-INF/services/javax.servlet.ServletContainerInitializer':continue
     if entry.filename.upper().endswith(('.SF','.RSA','.DSA')):raise SystemExit('Unexpected signed JAR; refuse filtered packaging')
     output.writestr(entry,source.read(entry.filename))
  else:shutil.copyfile(path,target/name)
print(':'.join(paths))
