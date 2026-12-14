"""Compact existing WEB-136 evidence without converting failed rows to PASS."""
import argparse,hashlib,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];ACTIVE=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-136')
p=argparse.ArgumentParser();p.add_argument('--baseline',required=True);a=p.parse_args()
baseline=(ROOT/a.baseline).resolve();assert baseline.is_relative_to(ACTIVE.resolve())
comparison=json.loads(baseline.read_text());sources=[];rows=[]
for path in sorted([*ACTIVE.glob('*-installed-playback.json'),*((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-137')).glob('*-installed-playback.json')]):
 data=json.loads(path.read_text());sources.append({'path':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 for row in data.get('rows',[]):
  item={k:row.get(k) for k in ('engine','mode','bufferPreset','seekPath','actual','browserEngine','startupWallMs','firstFrameMs','watchControlMs','producerTiming','seeks','passed','skipped','reason')}
  item.update(report=str(path),build=data.get('build',data.get('warSha256')),completePass=data.get('passed',False),error=data.get('error'),cleanupVerified=bool(data.get('finalActivity',{}).get('safeToRestart')) and data.get('finalSocketState',{}).get('activeWriters')==0)
  item['slowControls']=[{k:c.get(k) for k in ('action','elapsedMs','workerMs','connectMs','headersMs','error')} for c in data.get('controls',[]) if c.get('elapsedMs',0)>1000 or c.get('error')]
  rows.append(item)
def distribution(values):
 return {'count':len(values),'minMs':round(min(values),1),'medianMs':round(statistics.median(values),1),'maxMs':round(max(values),1)} if values else None
summary=[]
# Matched regular baseline only: trials2/3 exclude the known competing-browser
# first-trial rows. A failed teardown is not a complete pass even if frames ran.
for engine in ('chromium','webkit'):
 for mode in ('websocket','hls','mpegts'):
  runs=[r for r in comparison['runs'] if r['engine']==engine and r['mode']==mode and r.get('trial',0)>=2]
  passed=[r['rows'][0] for r in runs if r.get('passed') and r.get('rows') and r['rows'][0].get('passed')]
  summary.append({'engine':engine,'mode':mode,'passedRuns':len(passed),'attemptedRuns':len(runs),'startupWitnessWall':distribution([r['startupWallMs'] for r in passed]),'startupApplicationProgress':distribution([r['firstFrameMs'] for r in passed]),'seekWitnessWall':distribution([s['wallMs'] for r in passed for s in r['seeks']]),'seekApplicationProgress':distribution([s['firstFrameMs'] for r in passed for s in r['seeks']])})
framing=[]
for path in sorted(ACTIVE.glob('*-framing.json')):
 data=json.loads(path.read_text());groups=[]
 for engine in ('chromium','webkit'):
  keys=sorted({(r['mode'],r['fragmentUs'],r['probe']) for r in data['runs'] if r['engine']==engine})
  for mode,fragment,probe in keys:
   group=[r for r in data['runs'] if (r['engine'],r['mode'],r['fragmentUs'],r['probe'])==(engine,mode,fragment,probe)];good=[r['firstFrameMs'] for r in group if r.get('passed')]
   groups.append({'engine':engine,'mode':mode,'fragmentUs':fragment,'probe':probe,'passed':len(good),'attempted':len(group),'firstFrame':distribution(good),'errors':sorted({e for r in group for e in r.get('errors',[])})})
  # A corrected prototype must keep its original failures in the summary.
 framing.append({'report':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'completed':data.get('completed'),'delayMoov':data.get('delayMoov',False),'activeProcessesAtEnd':data.get('activeProcessesAtEnd'),'groups':groups})
segments=[{'report':p.name,**json.loads(p.read_text())} for p in sorted(ACTIVE.glob('*-segments.json'))]
report={'schemaVersion':1,'task':'WEB-136','physicalPhone':False,'baseline':str(baseline),'regularSummary':summary,'runs':rows,'framing':framing,'segments':segments,'sources':sources}
target=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-136/METRICS.json';target.parent.mkdir(parents=True,exist_ok=True)
if target.exists():assert json.loads(target.read_text()).get('task')=='WEB-136'
target.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'regularSummary':summary,'componentReports':len(framing),'installedReports':len(sources)},indent=2))
