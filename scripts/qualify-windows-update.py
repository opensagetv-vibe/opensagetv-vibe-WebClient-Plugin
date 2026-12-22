"""STOCK-010 exact new Web build via normal stock plugin manager only."""
import importlib.util,io,hashlib,json,time,zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
import paramiko
def module(name,file):
 sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(file));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
rootPath=Path('C:/TMP_SAGETV_DOCKER')
m=rootPath/'projects/opensagetv-vibe-ffmpeg-mim/code/mim/tests/windows_qualification.py'
spec=importlib.util.spec_from_file_location('windows',m);w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
from types import SimpleNamespace
from urllib.request import Request,build_opener,ProxyHandler
from urllib.parse import urlencode
def call(action,**values):
 cfg=w.configuration();values={'action':action,**{k:str(v).lower() if isinstance(v,bool) else str(v) for k,v in values.items()}}
 request=Request('http://192.168.10.226:8270/v1/control',data=urlencode(values).encode(),headers={'Authorization':'Bearer '+cfg['core_mcp_token']})
 with build_opener(ProxyHandler({})).open(request,timeout=150) as response:result=json.load(response)
 assert result.get('ok'),result
 return result
c=SimpleNamespace(ROOT=rootPath,connect=lambda:w.connect(w.configuration()),powershell=w.powershell)
api=SimpleNamespace(call=call,configuration=w.configuration)
assert api.call('server.activity')['safeToRestart'] is True
stamp=time.strftime('%Y%m%d.%H%M%S',time.gmtime());version='3.3.0.'+stamp
war=(c.ROOT/'projects/opensagetv-vibe-WebClient-Plugin/dist/SageTVWebPlayer.war').read_bytes()
payload=io.BytesIO()
with zipfile.ZipFile(payload,'w',zipfile.ZIP_DEFLATED) as z:
 info=zipfile.ZipInfo('jetty/webapps/SageTVWebPlayer.war',time.gmtime()[:6]);info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,war)
data=payload.getvalue();t=c.connect()
try:
 s=paramiko.SFTPClient.from_transport(t);home='C:/Program Files/SageTV/SageTV';catalogpath=home+'/SageTVPluginsDev.xml'
 with s.open(catalogpath,'rb') as f:original=f.read()
 catalog=ET.fromstring(original);entry=next(e for e in catalog if e.findtext('Identifier')=='sagetvwebplayerwindows');entry.find('Version').text=version
 path='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-010/sagetv-webplayer-'+version+'.zip'
 with s.open(path,'wb') as f:f.write(data)
 p=entry.find('Package');p.find('Location').text='file:/'+path;p.find('MD5').text=hashlib.md5(data).hexdigest()
 with s.open(catalogpath,'rb') as f:assert f.read()==original
 with s.open(catalogpath,'wb') as f:f.write(ET.tostring(catalog,encoding='utf-8',xml_declaration=True))
finally:t.close()
r={'task':'WEB-161','host':'192.168.10.226','version':version,'warSha256':hashlib.sha256(war).hexdigest()};out=c.ROOT/'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-161'/('web-update-'+stamp+'.json');out.parent.mkdir(parents=True,exist_ok=True)
def save():out.write_text(json.dumps(r,indent=2)+'\n')
r['inspect']=api.call('plugin.inspect',plugin_id='sagetvwebplayerwindows',refresh=True);assert r['inspect']['version']==version;assert api.call('server.activity')['safeToRestart']
r['job']=api.call('plugin.install',plugin_id='sagetvwebplayerwindows',expected_version=version,catalog_checkpoint=r['inspect']['catalogCheckpoint'],confirm=True);save()
deadline=time.monotonic()+180
while not r['job']['terminal']:
 time.sleep(2);r['job']=api.call('plugin.install_status',job_id=r['job']['jobId']);save();assert time.monotonic()<deadline
assert r['job']['phase'] in ('complete','restart_required'),r['job'];save()
print(json.dumps({'version':version,'jobId':r['job']['jobId'],'phase':r['job']['phase'],'restartRequired':r['job']['restartRequired'],'warSha256':r['warSha256']}))
