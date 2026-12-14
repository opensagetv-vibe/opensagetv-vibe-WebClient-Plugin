"""Read-only connection/response phase timing; no playback controls or retries."""
import argparse,http.client,importlib.util,json,time,urllib.parse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--run-stock232',action='store_true');p.add_argument('--label',required=True);p.add_argument('--count',type=int,default=20);p.add_argument('--urllib',action='store_true');a=p.parse_args()
assert a.run_stock232 and a.label in ('host','container') and 1<=a.count<=30
s=importlib.util.spec_from_file_location('c',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration();u=urllib.parse.urlparse(cfg['core_mcp_base_url']);assert u.scheme=='http'
rows=[]
originalConnect=http.client.HTTPConnection.connect;originalResponse=http.client.HTTPConnection.getresponse
def connect(self):
 t=time.monotonic()
 try:return originalConnect(self)
 finally:row['connectMs']=round((time.monotonic()-t)*1000)
def response(self):
 t=time.monotonic()
 try:return originalResponse(self)
 finally:row['headersMs']=round((time.monotonic()-t)*1000)
if a.urllib:http.client.HTTPConnection.connect=connect;http.client.HTTPConnection.getresponse=response
try:
 for i in range(a.count):
  row={'index':i+1};connection=http.client.HTTPConnection(u.hostname,u.port or 80,timeout=20);began=time.monotonic()
  try:
   if a.urllib:
    data=C.request(cfg,'/v1/control',{'action':'diagnostics.threads'},mcp=True);row['totalMs']=round((time.monotonic()-began)*1000);row['serverTimestampMs']=data.get('timestampMs');row['status']=200
    continue
   connection.connect();connected=time.monotonic();row['connectMs']=round((connected-began)*1000)
   connection.request('POST',u.path.rstrip('/')+'/v1/control',body=urllib.parse.urlencode({'action':'diagnostics.threads'}),headers={'Authorization':'Bearer '+cfg['core_mcp_token'],'Content-Type':'application/x-www-form-urlencoded'})
   sent=time.monotonic();row['sendMs']=round((sent-connected)*1000);reply=connection.getresponse();row['headersMs']=round((time.monotonic()-sent)*1000);body=reply.read(1024*1024+1);row['status']=reply.status;row['totalMs']=round((time.monotonic()-began)*1000)
   assert len(body)<1024*1024 and reply.status==200;data=json.loads(body);row['serverTimestampMs']=data.get('timestampMs')
  except Exception as e:row['error']=str(e)[:200]
  finally:connection.close();rows.append(row);print(json.dumps(row),flush=True)
finally:
 out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-136');out.mkdir(parents=True,exist_ok=True);path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+a.label+'-network.json');path.write_text(json.dumps({'label':a.label,'urllib':a.urllib,'rows':rows},indent=2)+'\n')
