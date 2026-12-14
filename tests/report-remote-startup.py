"""Compact exact WEB-138 evidence; no promotion of failed/physical gates."""
import hashlib,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ACTIVE=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-138')
OUT=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-138'
baseline='20261201T104221Z-installed-playback.json'
rows=[];gates=[]
for path in sorted(ACTIVE.glob('*-installed-playback.json')):
 data=json.loads(path.read_text())
 gate={'report':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'passed':data.get('passed',False),'rows':[]}
 if not data.get('passed'):gate['boundary']='Invalid/aborted harness run; excluded from timing comparison'
 else:
  assert data.get('runtimeOptInRestored') and data['finalActivity']['safeToRestart']
  assert data['finalSocketState']['activeSockets']==data['finalSocketState']['activeWriters']==0
 for source in data.get('rows',[]):
  settings=source.get('initialSettings',{}).get('effective',{})
  policy=source.get('startupPolicy',{}) or {}
  rates=source.get('rateSamples',[])
  changes=[]
  for sample in rates:
   target=sample.get('target') or {}
   rate=target.get('appliedKbps')
   if rate and (not changes or changes[-1]['appliedKbps']!=rate):
    changes.append({'positionSeconds':sample['time'],'appliedKbps':rate,'state':target.get('state'),'sameProcess':target.get('sameProcess'),'ceilingKbps':target.get('ceilingKbps')})
  row={'engine':source['engine'],'phase':'baseline' if path.name==baseline else 'candidate','passed':source.get('passed',False),
       'startupWitnessWallMs':source.get('startupWallMs'),'observedProgressMs':source.get('firstFrameMs'),
       'initialTargetKbps':settings.get('videoTargetKbps'),'effectiveEncoder':settings.get('effectiveEncoder'),
       'hardwareDecode':settings.get('hardwareDecode'),'hardwareFilters':settings.get('hardwareFilters'),
       'producerTiming':source.get('producerTiming'),'remoteLink':source.get('remoteLink'),
       'policyRevision':policy.get('startupBitratePolicyRevision'),'maximumCeilingKbps':(policy.get('runtimeBitrateControl') or {}).get('ceilingKbps'),
       'rateChanges':changes,'rateSampleCount':len(rates),'sampleProducerCount':len({x['producer'] for x in rates}),
       'sampledPositionAdvanceSeconds':round(rates[-1]['time']-rates[0]['time'],3) if rates else None,
       'sampledReserveRangeSeconds':[round(min(x['ahead'] for x in rates),3),round(max(x['ahead'] for x in rates),3)] if rates else None,
       'seeks':[{'targetMs':x['targetMs'],'wallMs':x['wallMs'],'observedProgressMs':x['firstFrameMs'],'targetKbps':x.get('settings',{}).get('effective',{}).get('videoTargetKbps')} for x in source.get('seeks',[])]}
  for key in ('cea608VisibleAfterSeek','captionOffClears','reserveSeconds','reserveMinimumSeconds','pauseResumeSameProducer','afterResumeAhead','tail'):
   if key in source:row[key]=source[key]
  gate['rows'].append(row)
  if source.get('remoteLink',{}).get('capKbps')==800:
   row['qualificationBoundary']='Automatic same-process downshift and retained seek rate only. Intermittent rebuffering remains in this75-sample800kbps stress run; not steady-playback qualification. WEB-139 retains feedback/control-delay investigation.'
  if data.get('passed') and not rates:rows.append(row)
 gates.append(gate)
summary=[]
for engine in ('chromium','webkit'):
 for phase in ('baseline','candidate'):
  selected=[r for r in rows if r['engine']==engine and r['phase']==phase]
  seeks=[s['observedProgressMs'] for r in selected for s in r['seeks']]
  if seeks:summary.append({'engine':engine,'phase':phase,'seekCount':len(seeks),'seekMedianMs':statistics.median(seeks),'seekMinMs':min(seeks),'seekMaxMs':max(seeks),'startupSamplesMs':[r['observedProgressMs'] for r in selected],'startupWitnessSamplesMs':[r['startupWitnessWallMs'] for r in selected]})
info=json.loads((ROOT/'BUILD_INFO.json').read_text())
aborts=[]
for p in ACTIVE.glob('*aborted-settle.json'):
 aborts.append({'report':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'record':json.loads(p.read_text())})
report={'task':'WEB-138','physicalPhone':False,'physicalVpn':False,'model':'Real HLS through exact-origin application-layer proxy; media payload cap and added per-request latency, not full TCP/VPN simulation','developmentSnapshot':info['development_snapshot'],'warSha256':info['war_sha256'],'baselineWarSha256':'2c9c202687fdcae77257f3fcbf0a2c76ca633552122d3ebf0fc4fd1167a46c48','summary':summary,'gates':gates,'harnessAborts':aborts,'rawPolicy':'Reviewed completed/corrected raw files retire recoverably to root deleteme with receipt; meaningful measurements and failure dispositions remain here.'}
OUT.mkdir(parents=True,exist_ok=True)
if (OUT/'GATES.json').exists():
 previous=json.loads((OUT/'GATES.json').read_text())
 assert {g['report'] for g in previous['gates']}<={g['report'] for g in gates},'Raw inputs retired: refuse replacing fuller compact evidence; use its retirement receipt'
(OUT/'GATES.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'compactReport':str(OUT/'GATES.json'),'summary':summary},indent=2))
