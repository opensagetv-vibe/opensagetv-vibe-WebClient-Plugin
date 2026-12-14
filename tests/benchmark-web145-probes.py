"""Explicit isolated real-GPU capability A/B; no installed plugin/Core edits."""
import argparse,hashlib,importlib.util,json,re,shlex,time,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--run-stock232',action='store_true');a=p.parse_args()
if not a.run_stock232:raise SystemExit('Explicit isolated stock232 experiment required')
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-145');out.mkdir(parents=True,exist_ok=True)
baseline=out/'baseline-web143.war';candidate=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war'
test=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes/org/opensagetv/webplayer/StartupProbeTiming.class'
unpack=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes/UnpackStartupProbe.class'
for path in (baseline,candidate,test,unpack):assert path.is_file() and not path.is_symlink()
for path in (baseline,candidate):
 with zipfile.ZipFile(path) as archive:
  assert all(not n.startswith(('/','\\')) and '..' not in Path(n).parts for n in archive.namelist())
report={'passed':False,'componentOnly':True,'artificialCacheAge':True,'installedCodeChanged':False,'rows':[],
        'baselineSha256':hashlib.sha256(baseline.read_bytes()).hexdigest(),'candidateSha256':hashlib.sha256(candidate.read_bytes()).hexdigest()}
assert C.activity(cfg).get('safeToRestart'),'Preserve active users/recordings'
with C.ssh(cfg) as ssh:
 name=shlex.quote(cfg['unraid_container_name']);host=None;inside=None
 try:
  host=C.remote(ssh,'mktemp -d /tmp/vibe-web145-host.XXXXXX').strip();assert re.fullmatch(r'/tmp/vibe-web145-host\.[a-zA-Z0-9]{6}',host)
  inside=C.remote(ssh,'docker exec '+name+' mktemp -d /tmp/vibe-web145-probe.XXXXXX').strip();assert re.fullmatch(r'/tmp/vibe-web145-probe\.[a-zA-Z0-9]{6}',inside)
  with ssh.open_sftp() as files:
   for local,label in ((baseline,'baseline.war'),(candidate,'candidate.war'),(test,'StartupProbeTiming.class'),(unpack,'UnpackStartupProbe.class')):files.put(str(local),host+'/'+label)
  for label in ('baseline.war','candidate.war','StartupProbeTiming.class','UnpackStartupProbe.class'):
   C.remote(ssh,'docker cp '+shlex.quote(host+'/'+label)+' '+shlex.quote(cfg['unraid_container_name']+':'+inside+'/'+label))
  for label in ('baseline','candidate'):
   directory=inside+'/'+label
   C.remote(ssh,'docker exec '+name+' mkdir '+shlex.quote(directory))
   C.remote(ssh,'docker exec '+name+' java -cp '+shlex.quote(inside)+' UnpackStartupProbe '+shlex.quote(inside+'/'+label+'.war')+' '+shlex.quote(directory))
   C.remote(ssh,'docker exec '+name+' cp '+shlex.quote(inside+'/StartupProbeTiming.class')+' '+shlex.quote(directory+'/WEB-INF/classes/org/opensagetv/webplayer/StartupProbeTiming.class'))
  for label in ('baseline','candidate','candidate','baseline'):
   assert C.activity(cfg).get('safeToRestart'),'Activity changed; do not start another probe'
   cp=inside+'/'+label+'/WEB-INF/classes';began=time.monotonic()
   raw=C.remote(ssh,'docker exec -w /opt/sagetv/server '+name+' java -cp '+shlex.quote(cp)+' org.opensagetv.webplayer.StartupProbeTiming /opt/sagetv/server/SageTVTranscoder')
   row={'version':label,'wallMs':round((time.monotonic()-began)*1000),**json.loads(raw)};report['rows'].append(row);print(json.dumps(row),flush=True)
  report['passed']=all(r['hardware'] and r['decode'] and r['filters'] for r in report['rows'])
 finally:
  # Exact independently resolved system-created temporary trees only.
  if inside:
   resolved=C.remote(ssh,'docker exec '+name+' readlink -f '+shlex.quote(inside)).strip();assert resolved==inside and re.fullmatch(r'/tmp/vibe-web145-probe\.[a-zA-Z0-9]{6}',resolved)
   C.remote(ssh,'docker exec '+name+' rm -r -- '+shlex.quote(inside))
  if host:
   resolved=C.remote(ssh,'readlink -f '+shlex.quote(host)).strip();assert resolved==host and re.fullmatch(r'/tmp/vibe-web145-host\.[a-zA-Z0-9]{6}',resolved)
   C.remote(ssh,'rm -r -- '+shlex.quote(host))
  report['temporaryTreesRemoved']=True;report['finalActivity']=C.activity(cfg)
  path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-probe-comparison.json');path.write_text(json.dumps(report,indent=2)+'\n')
  print(json.dumps({'passed':report['passed'],'report':str(path)}),flush=True)
raise SystemExit(0 if report['passed'] else 1)
