"""Read-only current phone feedback during an operator-confirmed cellular/VPN run.

No Watch/seek/retune/recovery/network setting or inspector connection. Reported
browser clocks are not a substitute for actual HDMI pictures. No WAN-shaping
or root-cause proof is inferred from a short healthy observation.
"""
import argparse,importlib.util,json,time
from datetime import datetime,timezone
from pathlib import Path
from field_candidate import playback_revision

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--media-id',type=int,required=True)
p.add_argument('--seconds',type=int,default=60)
a=p.parse_args()
if a.media_id<=0 or not 15<=a.seconds<=180:p.error('Positive exact media and15..180s required')
cfg=C.configuration();identity='123c8282e1ee'
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121')/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-vpn-phone-health.json')
out.parent.mkdir(parents=True,exist_ok=True)
report=dict(passed=False,readOnly=True,physicalPictureProof=False,
            route='Operator-confirmed cellular/VPN; not independently measured carrier',
            expectedMediaId=a.media_id,expectedRevision=playback_revision(ROOT).split('-')[-1],samples=[])
def mcp(action,**values):return C.request(cfg,'/v1/control',dict(action=action,**values),mcp=True,timeout=10)
began=time.monotonic();owned=None
try:
    while True:
        if mcp('ui.list').get('contexts')!=[identity]:raise RuntimeError('Preserve other clients; exact single phone required')
        native=mcp('ui.state',context=identity)
        if not native.get('fullyLoaded') or (native.get('media') or {}).get('mediaFileId')!=a.media_id:
            raise RuntimeError('Reviewed phone source changed; no input replay')
        history=C.request(cfg,'/SageTVWebPlayer/api/support?action=streamHealth',timeout=10)
        now=time.time()*1000
        fresh=[x for x in history.get('sessions',[]) if x.get('samples') and
               x['samples'][-1].get('mediaId')==a.media_id and
               now-x['samples'][-1].get('atMs',0)<10000 and
               x['samples'][-1].get('browserFeedbackAgeMs',10000)<5000 and
               x['samples'][-1].get('browserRevision')==report['expectedRevision'] and
               not x['samples'][-1].get('browserEnded')]
        if len(fresh)!=1:raise RuntimeError('Fresh exact source/revision feedback absent or ambiguous')
        row=fresh[0]['samples'][-1]
        if owned is None:owned=fresh[0]['session'];report['producer']=owned
        if fresh[0]['session']!=owned:raise RuntimeError('Producer changed; preserve transition instead of guessing success')
        if row.get('nativeTransportError')!='none' or row.get('inputError')!='none':
            raise RuntimeError('Transport/input error observed; preserve the current diagnostic')
        if row.get('intentPaused') or row.get('paused') or row.get('seeking'):
            raise RuntimeError('Playback intent changed; no automatic correction')
        sample=dict(elapsedSeconds=round(time.monotonic()-began,3),health=row,
                    nativeTimeMs=native.get('mediaTimeMs'),nativeRawMs=native.get('rawMediaTimeMs'))
        report['samples'].append(sample)
        print(json.dumps(dict(elapsed=sample['elapsedSeconds'],browserMs=row.get('browserTimeMs'),
                              bufferMs=row.get('bufferAheadMs'),state=row.get('state'),
                              recoveries=row.get('browserRecoveryAttempts'))),flush=True)
        if time.monotonic()-began>=a.seconds:break
        time.sleep(min(5,max(.1,a.seconds-(time.monotonic()-began))))
    first=report['samples'][0]['health'];last=report['samples'][-1]['health']
    report['reportedClockAdvanceMs']=last['browserTimeMs']-first['browserTimeMs']
    report['reportedContinuityPassed']=report['reportedClockAdvanceMs']>=(a.seconds-5)*1000
    if not report['reportedContinuityPassed']:raise RuntimeError('Reported browser clock advanced too little; require picture/state diagnosis')
    report['passed']=True
except Exception as error:
    report.update(errorType=type(error).__name__,error=str(error)[:240] if isinstance(error,RuntimeError) else 'Read-only observation unavailable')
finally:
    report['elapsedSeconds']=round(time.monotonic()-began,3)
    with out.open('x',encoding='utf-8') as stream:json.dump(report,stream,indent=2)
print(json.dumps(dict(passed=report['passed'],samples=len(report['samples']),report=str(out))))
raise SystemExit(0 if report['passed'] else 1)
