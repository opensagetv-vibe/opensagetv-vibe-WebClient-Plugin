"""Exact local Web install through bounded MCP; never copies installed WAR/Core."""
import argparse,importlib.util,json,time,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
def main():
 p=argparse.ArgumentParser();p.add_argument('--expected-version',required=True);p.add_argument('--task',required=True);p.add_argument('--job-id');p.add_argument('--server',choices=['vibe','ubuntu_gpu'],default='vibe');a=p.parse_args()
 import re,shlex
 if not re.fullmatch(r'WEB-\d{3}',a.task):p.error('Exact owning Web task required')
 base_version=(ROOT/'VERSION').read_text().strip()
 if not re.fullmatch(re.escape(base_version)+r'\.\d{8}\.\d{6}',a.expected_version):p.error('Exact inspected local snapshot of the current version required')
 cfg=C.configuration(a.server);out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active')/a.task;out.mkdir(parents=True,exist_ok=True)
 path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-manager-install.json');r={'passed':False,'expectedVersion':a.expected_version}
 def core(action,**values):return C.request(cfg,'/v1/control',{'action':action,**values},mcp=True)
 try:
  r['before']=C.activity(cfg)
  with C.ssh(cfg) as ssh:
   name=shlex.quote(cfg['unraid_container_name']);r['stockBefore']=C.remote(ssh,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c .sagetv-gpu-stock/protected.sha256');assert r['stockBefore'].count(': OK')==20
   r['warBeforeSha256']=C.remote(ssh,'docker exec '+name+' sha256sum /opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war').split()[0]
  if a.job_id:job=core('plugin.install_status',job_id=a.job_id)
  else:
   assert r['before'].get('safeToRestart'),'Preserve active recordings/users'
   info=core('plugin.inspect',plugin_id='sagetvwebplayer',refresh=True);assert info['version']==a.expected_version and info['compatible']
   job=core('plugin.install',plugin_id=info['pluginId'],expected_version=info['version'],catalog_checkpoint=info['catalogCheckpoint'],confirm='true')
  r['jobId']=job['jobId'];path.write_text(json.dumps(r,indent=2));print(json.dumps({'jobId':job['jobId'],'phase':job['phase']}),flush=True)
  deadline=time.monotonic()+180
  while not job['terminal']:
   assert time.monotonic()<deadline,'Inspect original job; no install replay';time.sleep(2);job=core('plugin.install_status',job_id=job['jobId'])
  r['job']=job
  if job['phase']=='restart_required':
   r['pendingRestart']=True
   r['installed']=core('plugin.inspect',plugin_id='sagetvwebplayer')
   r['after']=C.activity(cfg)
   return # Accepted installation is pending; never claim loaded success or replay it.
  assert job['phase']=='complete','Plugin manager failed; inspect original job before any new request'
  r['installed']=core('plugin.inspect',plugin_id='sagetvwebplayer');assert r['installed']['installedVersion']==a.expected_version
  with C.ssh(cfg) as ssh:
   r['stockAfter']=C.remote(ssh,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c .sagetv-gpu-stock/protected.sha256');assert r['stockAfter']==r['stockBefore']
   r['warSha256']=C.remote(ssh,'docker exec '+name+' sha256sum /opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war').split()[0]
  assert r['warSha256']==hashlib.sha256((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war').read_bytes()).hexdigest()
  r['after']=C.activity(cfg);r['passed']=True
 finally:
  path.write_text(json.dumps(r,indent=2));print(json.dumps({k:v for k,v in r.items() if k in ('passed','pendingRestart','jobId','warSha256','after')}),flush=True)
if __name__=='__main__':main()
