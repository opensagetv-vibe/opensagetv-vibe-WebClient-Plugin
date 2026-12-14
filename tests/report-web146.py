"""Compact exact-build WEB-146 evidence; refuses empty input after retirement."""
import hashlib,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
active=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-146');out=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-146'
paths=sorted(active.glob('*.json'))
if not paths:raise SystemExit('No active evidence; preserve existing compact result after retirement')
previous=json.loads((out/'COMPARISON.json').read_text()) if (out/'COMPARISON.json').exists() else {}
installs=list(previous.get('installs',[]));attempts=list(previous.get('attempts',[]))
for path in paths:
 data=json.loads(path.read_text());digest=hashlib.sha256(path.read_bytes()).hexdigest()
 if path.name.endswith('-manager-install.json'):
  installs=[x for x in installs if x['file']!=path.name]
  installs.append({'file':path.name,'sha256':digest,'passed':data.get('passed'),
    'snapshot':data.get('expectedVersion'),'warSha256':data.get('warSha256'),'stockBeforeAfterEqual':data.get('stockBefore')==data.get('stockAfter'),'activity':data.get('after')})
for path in paths:
 if path.name.endswith('-manager-install.json'):continue
 data=json.loads(path.read_text());prior=[x for x in installs if x['file']<path.name]
 entry={'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
   'snapshot':prior[-1]['snapshot'] if prior else None,'passed':data.get('passed'),
   'error':data.get('error',data.get('failure')),'rows':[]}
 for row in data.get('rows',[]):
  keep={k:row[k] for k in ('engine','mode','passed','failure','startupWallMs','firstPictureWallMs','watchControlMs','producerTiming','reorderedSeek',
    'delayedBufferedAckMs','cea608VisibleAfterSeek','captionOffClears','pauseResume','pauseResumeSameProducer','tail','gate','targetSeconds','firstNewFrame','nativeCursor') if k in row}
  keep['seeks']=[{k:v for k,v in seek.items() if k in ('targetMs','inOldDecoderBuffer','controlMs','wallMs','firstPictureWallMs','timeMs','actual','sameProducer','decoderLocal','stockClock','browserAtStockClockMs','timelinePhase')} for seek in row.get('seeks',[])]
  if row.get('failureTimeline'):keep['failureTimeline']={k:row['failureTimeline'].get(k) for k in ('source','producer','requestedPositionMs','displayedPositionMs','phase','bufferedSeekCompleted','bufferedSeekFallbacks')}
  keep['proposals']=[{'targetMs':x['targetMs'],'localProposal':x.get('localProposal'),
     'observedMs':x['state'].get('timeMs')} for x in row.get('beforeSeeks',[])]
  keep['controls']=[{'request':r.get('request'),'reply':r.get('reply')} for r in row.get('seekResponses',[])]
  # Preserve the meaningful TCP/observer distinction without every raw JVM or
  # unrelated stream-health sample. Ordered controls are never replayed.
  entry['rows'].append(keep)
 entry['controlPhases']=[{k:v for k,v in control.items() if k!='slowCallThreads'} for control in data.get('controls',[])]
 entry['inputScriptHashes']=data.get('inputScriptHashes')
 entry['finalActivity']=data.get('finalActivity')
 entry['runtimeOptInRestored']=data.get('runtimeOptInRestored')
 if 'browser' in data:entry.update(browser=data['browser'],stv=data.get('stv'),touch=data.get('touch'),pageErrors=data.get('pageErrors'))
 attempts=[x for x in attempts if x['file']!=path.name];attempts.append(entry)
installs.sort(key=lambda x:x['file']);attempts.sort(key=lambda x:x['file'])
info=json.loads((ROOT/'BUILD_INFO.json').read_text());current=info['development_snapshot'];groups={}
for attempt in attempts:
 if attempt['snapshot']!=current:continue
 for row in attempt['rows']:
  if not row.get('passed'):continue
  for seek in row.get('seeks',[]):
   value=seek.get('firstPictureWallMs')
   if value is None:continue
   key=' / '.join((row['engine'],row['mode'],'buffered-local' if seek.get('decoderLocal') else 'replacement'))
   groups.setdefault(key,[]).append(value)
result={'task':'WEB-146','physicalPhone':False,'currentSnapshot':current,'warSha256':info['war_sha256'],
 'rawDisposition':'Meaningful results retained here; raw owned inputs may be recoverably retired to root deleteme after closure.',
 'installs':installs,'attempts':attempts,
 'currentFrameMs':{k:{'n':len(v),'min':min(v),'median':statistics.median(v),'max':max(v),'samples':v} for k,v in groups.items()}}
out.mkdir(parents=True,exist_ok=True);(out/'COMPARISON.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'attempts':len(attempts),'installs':len(installs),'currentFrameMs':result['currentFrameMs']}))
