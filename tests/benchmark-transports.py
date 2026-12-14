"""Repeated installed stock232 transport comparison, one producer/UI at a time."""
import argparse,json,subprocess,sys,time,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-136');OUT.mkdir(parents=True,exist_ok=True)
p=argparse.ArgumentParser();p.add_argument('--run-stock232',action='store_true');p.add_argument('--repeats',type=int,default=3);p.add_argument('--skip-native',action='store_true');p.add_argument('--buffer-preset',choices=('auto','lowdelay','stable'),default='auto');p.add_argument('--modes',default='websocket,hls,mpegts');a=p.parse_args()
if not a.run_stock232 or not 1<=a.repeats<=5:raise SystemExit('Explicit bounded commissioning required')
selected=a.modes.split(',');assert len(set(selected))==len(selected) and all(m in ('websocket','hls','mpegts') for m in selected)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());path=OUT/(stamp+'-comparison.json');report={'completed':False,'runs':[],'physicalPhone':False,'profile':{'videoKbps':2000,'height':480,'encoder':'auto','bufferSeconds':30,'bufferPreset':a.buffer_preset,'fixture':'VibeSeekTest-1080i-MPEG2-AC3-CC.ts'}}
for trial in range(a.repeats):
 for engine in ('chromium','webkit'):
  # Rotate ordering to reduce warm-cache/order bias; no simultaneous encoders.
  modes=selected[trial%len(selected):]+selected[:trial%len(selected)]
  for mode in modes:
   command=[sys.executable,str(ROOT/'tests/installed-websocket.py'),'--run-stock232','--benchmark','--task','WEB-136','--engines',engine,'--modes',mode,'--buffer-preset',a.buffer_preset]
   if trial==0 and engine=='chromium' and mode=='hls':command.append('--capture-sample')
   before=set(OUT.glob('*-installed-playback.json'));result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=240)
   created=set(OUT.glob('*-installed-playback.json'))-before
   if len(created)!=1:raise RuntimeError('Missing/ambiguous owned result; inspect before more tests')
   source=created.pop();data=json.loads(source.read_text());record={'trial':trial+1,'engine':engine,'mode':mode,'exitCode':result.returncode,'report':str(source),**data}
   report['runs'].append(record);path.write_text(json.dumps(report,indent=2)+'\n')
   print(json.dumps({'trial':trial+1,'engine':engine,'mode':mode,'passed':data['passed'],'startupMs':data.get('rows',[{}])[0].get('startupWallMs')}),flush=True)
   if not data.get('finalActivity',{}).get('safeToRestart') or data.get('finalSocketState',{}).get('activeWriters',1):raise RuntimeError('Preserve active users or incomplete cleanup; do not continue')
# Native is a real host capability probe, not a spoofed Safari decoder.
for engine in (() if a.skip_native else ('chromium','webkit')):
 before=set(OUT.glob('*-installed-playback.json'));result=subprocess.run([sys.executable,str(ROOT/'tests/installed-websocket.py'),'--run-stock232','--benchmark','--task','WEB-136','--engines',engine,'--modes','native'],cwd=ROOT,capture_output=True,text=True,timeout=240)
 created=set(OUT.glob('*-installed-playback.json'))-before;assert len(created)==1
 source=created.pop();data=json.loads(source.read_text());report['runs'].append({'engine':engine,'mode':'native','trial':1,'exitCode':result.returncode,'report':str(source),**data});path.write_text(json.dumps(report,indent=2)+'\n')
 if not data.get('finalActivity',{}).get('safeToRestart'):raise RuntimeError('Native probe teardown unverified')
summary=[]
for engine in ('chromium','webkit'):
 for mode in ('websocket','hls','mpegts','native'):
  runs=[r for r in report['runs'] if r['engine']==engine and r['mode']==mode];rows=[r['rows'][0] for r in runs if r.get('passed') and r.get('rows') and not r['rows'][0].get('skipped')]
  def distribution(values):return {'count':len(values),'minMs':min(values),'medianMs':statistics.median(values),'maxMs':max(values)} if values else None
  summary.append({'engine':engine,'mode':mode,'passedRuns':len(rows),'attemptedRuns':len(runs),'startup':distribution([r['startupWallMs'] for r in rows]),'seekWall':distribution([s['wallMs'] for r in rows for s in r['seeks']]),'seekFirstFrame':distribution([s['firstFrameMs'] for r in rows for s in r['seeks']])})
report.update(completed=True,summary=summary);path.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'report':str(path),'summary':summary}),flush=True)
