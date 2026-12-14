"""Read-only evidence reduction; never turn an incomplete attempt into PASS."""
import hashlib,json,math,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ACTIVE=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-145')
FINAL_HASH='2cdb537e60e6520b0ae81e936672153025239423c88d4e40a0359a62af0c4c0c'
installs=[]
for path in sorted(ACTIVE.glob('*-manager-install.json')):
 data=json.loads(path.read_text());installs.append({'file':path.name,'passed':data.get('passed'),
  'version':data.get('expectedVersion'),'warSha256':data.get('warSha256'),'before':data.get('before'),'after':data.get('after')})
stages={
 '20261202T163358Z':'baseline-web143',
 '20261202T164005Z':'candidate1-early-MSE',
 '20261202T164337Z':'candidate1-incomplete-input-change',
 '20261202T164814Z':'candidate2-early-MSE',
 '20261202T165552Z':'candidate2-early-MSE-failure',
 '20261202T165915Z':'candidate2-disposable-after-ready',
 '20261202T170425Z':'candidate3-after-ready',
 '20261202T170949Z':'candidate3-incomplete-input-change',
 '20261202T172737Z':'final4-idle-after-invalidated-DVD-proof',
}
attempts=[];rows=[]
for path in sorted(ACTIVE.glob('*-installed-playback.json')):
 data=json.loads(path.read_text());stage=stages.get(path.name[:16],'final4-readiness')
 attempt={'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
  'stage':stage,'passed':data.get('passed',False),'error':data.get('error'),
  'physicalPhone':False,'adaptive':data.get('adaptive',False),
  'finalActivity':data.get('finalActivity'),'finalSocketState':data.get('finalSocketState'),
  'runtimeOptInRestored':data.get('runtimeOptInRestored'),'inputScriptHashes':data.get('inputScriptHashes'),'realIdleInterval':data.get('realIdleInterval')}
 attempts.append(attempt)
 for original in data.get('rows',[]):
  row={k:original.get(k) for k in ('engine','mode','actual','latencyTrial','firstPictureWallMs','startupWallMs',
   'firstFrameMs','startupTiming','producerTiming','picturePhases','vendorResources','seeks','passed','failure',
   'cea608VisibleAfterSeek','captionOffClears','pauseResumeSameProducer','reserveSeconds','tail','steadyTail',
   'rateDirection','startupPolicy','initialSettings','rateSamples','remoteLink','startupUnderruns','startupRequestedKbps','startupObservations','realIdleHardwareProof')}
  row.update(stage=stage,report=path.name,batchPassed=bool(data.get('passed')),adaptive=bool(data.get('adaptive')))
  # Keep only meaningful startup/decoder evidence; not megabytes of thread/API history.
  if original.get('failureState'):
   s=original['failureState'];row['failureDiagnostic']={k:s.get(k) for k in ('error','firstFrameMs','attached','paused','localTimeSeconds','startupTiming','element')}
   row['failureDiagnostic']['producer']={k:(s.get('status') or {}).get(k) for k in ('encoder','hardwareDecode','hardwareFilters','playlistReady','segments','hlsSeconds','firstSegmentMs','error')}
   row['failureDiagnostic']['logs']=original.get('logs')
  # Drop bulk samples but preserve exact controller changes, producer custody and tail.
  samples=row.pop('rateSamples') or []
  row['rateSummary']={'samples':len(samples),'producerCount':len({s.get('producer') for s in samples}),
   'appliedKbps':sorted({(s.get('target') or {}).get('appliedKbps',0) for s in samples if (s.get('target') or {}).get('available')})}
  trace=original.get('mediaRequestTrace') or []
  row['httpTiming']={'requests':len(trace),'failures':[v for v in trace if v.get('failure')],
   'slowResponses':[v for v in trace if (v.get('timing') or {}).get('responseEnd',-1)>1000]}
  rows.append(row)
def distribution(values):
 values=[v for v in values if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)]
 return {'n':len(values),'minMs':round(min(values),2),'medianMs':round(statistics.median(values),2),'maxMs':round(max(values),2)} if values else None
groups=[]
for stage,engine,mode,adaptive,trial in sorted({(r['stage'],r['engine'],r['mode'],r['adaptive'],r['latencyTrial']) for r in rows}):
 selected=[r for r in rows if (r['stage'],r['engine'],r['mode'],r['adaptive'],r['latencyTrial'])==(stage,engine,mode,adaptive,trial) and r.get('passed')]
 seeks=[s for r in selected for s in r.get('seeks') or []]
 groups.append({'stage':stage,'engine':engine,'mode':mode,'adaptive':adaptive,'trial':trial,'measuredPassingRows':len(selected),
  'completeBatchRows':sum(r['batchPassed'] for r in selected),
  'startupControlToPicture':distribution([r.get('firstPictureWallMs') for r in selected]),
  'seekControlToPicture':distribution([s.get('firstPictureWallMs') for s in seeks])})
probe=[]
for path in sorted(ACTIVE.glob('*-probe-comparison.json')):
 data=json.loads(path.read_text());probe.append({'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),**data})
other=[]
for pattern in ('*-pwa.json','*-dvd-affected.json','*assets.json','*-readiness-payload.json'):
 for path in sorted(ACTIVE.glob(pattern)):
  data=json.loads(path.read_text());other.append({'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),**data})
if not attempts:raise ValueError('No active evidence; do not overwrite completed results after retirement')
report={'task':'WEB-145','installedWarSha256':FINAL_HASH,'physicalPhone':False,'installs':installs,
 'attempts':attempts,'rows':rows,'groups':groups,'componentExperiments':probe,'otherGates':other,
 'boundary':'Actual control-to-video-frame callback; >1s progress witness is separate. No Android OPENURL/FLUSH or physical Safari/VPN equivalence. Early-MSE withdrawal is not root-cause proof; artificial cache age is component-only.'}
target=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-145/COMPARISON.json';target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'attempts':len(attempts),'groups':groups},indent=2))
