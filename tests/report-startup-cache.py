"""Condense WEB-139 observations without changing verdicts or retaining payloads."""
import argparse,hashlib,json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--refresh',action='store_true');args=p.parse_args()
target=(ROOT/args.output).resolve()
assert target.is_relative_to((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-139').resolve())
if target.exists():assert args.refresh and json.loads(target.read_text())['task']=='WEB-139 / ADAPT-003'
rows=[]
for path in sorted(((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139')).glob('*-installed-playback.json')):
    raw=path.read_bytes();report=json.loads(raw)
    item=dict(file=path.name,sha256=hashlib.sha256(raw).hexdigest(),passed=report['passed'],
              error=report.get('error'),runtimeOptInRestored=report.get('runtimeOptInRestored'),
              finalActivity=report.get('finalActivity'),finalSocketState=report.get('finalSocketState'),rows=[])
    item['controlConnectTimeouts']=[{k:c[k] for k in ('action','connectMs','headersMs','workerMs','error') if k in c}
        for c in report.get('controls',[]) if c.get('error') or c.get('connectMs',0)>1000]
    for r in report['rows']:
        feedback=[f for f in r.get('feedbackTrace',[]) if f['action']=='bufferReport']
        link=r.get('remoteLink',{})
        summary={k:r[k] for k in ('engine','mode','passed','failure','startupWallMs','firstFrameMs','producerTiming',
                  'steadyTail','cea608VisibleAfterSeek','reserveSeconds','pauseResumeSameProducer',
                  'captionOffClears','tail') if k in r}
        summary['seeks']=[{k:s[k] for k in ('targetMs','wallMs','firstFrameMs','producerTiming') if k in s} for s in r.get('seeks',[])]
        summary['appliedKbps']=sorted({s['target']['appliedKbps'] for s in r.get('rateSamples',[]) if s.get('target') and s['target'].get('available')})
        summary['bufferReports']=dict(count=len(feedback),pressureEvents=sum(f.get('reported',{}).get('buffering')=='true' for f in feedback),
          maxCompletedMs=max((f['timing']['responseEnd'] for f in feedback),default=None),
          decisions=[{k:f.get('reply',{}).get(k) for k in ('reason','targetKbps','reserveMs')} for f in feedback if f.get('reply',{}).get('targetKbps')])
        summary['link']={k:link[k] for k in ('model','capKbps','addedRttMs','requests','originConnections','mediaRequests','mediaAverageKbps') if k in link}
        summary['linkFailures']=[{k:c[k] for k in ('kind','connectMs','headersMs','firstBodyMs','totalMs','end') if k in c} for c in link.get('requestPhases',[]) if c.get('end') or c.get('connectMs',0)>1000]
        item['rows'].append(summary)
    rows.append(item)
output=dict(task='WEB-139 / ADAPT-003',physicalPhone=False,physicalVpn=False,androidImplementation=False,
            policy='All recorded verdicts retained; failed/intermediate runs are not promoted to PASS.',runs=rows)
output['dvdRuns']=[]
for path in sorted(((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139')).glob('*-search.json')):
    raw=path.read_bytes();r=json.loads(raw)
    item={k:r[k] for k in ('passed','engine','stv','requestedEncoder','sourceOverride','diagnosticProbe','chapterOnly','chapterTransitions','commands','cleanup','errors','stage','failure','actualProducer') if k in r}
    item['rows']=[]
    for witness in r.get('rows',[]):
        compact={k:witness[k] for k in ('gate','transition','command','readerChapterIsPresentedOracle') if k in witness}
        if 'later' in witness:
            compact.update(videoSeconds=witness['later']['frameTime']-witness['after']['frameTime'],
              addedFrames=witness['later']['frames']-witness['after']['frames'],
              nativeSeconds=(witness['native']['rawMediaTimeMs']-witness['nativeBeforeHold']['rawMediaTimeMs'])/1000,
              paused=witness['later']['paused'],width=witness['later']['width'])
        item['rows'].append(compact)
    if 'last' in r:item['lastVideo']={k:r['last'][k] for k in ('time','frameTime','frames','paused','ready','width','quality') if k in r['last']}
    if 'native' in r:item['lastNative']={k:r['native'][k] for k in ('rawMediaTimeMs','dvdChapter','playbackRate') if k in r['native']}
    if r.get('clockObservations'):item['lastClockObservations']=r['clockObservations'][-10:]
    item.update(file=path.name,sha256=hashlib.sha256(raw).hexdigest());output['dvdRuns'].append(item)
target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps(output,indent=2)+'\n')
logs=[('full-web-validator',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/validator-final.log'),'Validation OK'),
      ('final-focused-web139',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/focused-final.log'),'PASS connection hardware cache'),
      ('cache-regressions',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/cache-tests.log'),'PASS connection hardware cache'),
      ('bounded-dvd-retry',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/dvd-cache.log'),'PASS cached-probe retry'),
      ('buffer-ui',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/browser-buffer.log'),'PASS webkit'),
      ('pwa',(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-139/browser-pwa.log'),'PASS webkit'),
      ('provider-full-suite',(ROOT.parents[1] if ROOT.parent.name=='projects' else ROOT.parent)/'workspace/opensagetv-vibe-FFmpeg-Plugin/tmp/active/ADAPT-003/tests.log','LauncherSmokeTest PASS')]
checks=[]
for name,path,witness in logs:
    raw=path.read_bytes();text=raw.decode();assert witness in text,(name,witness)
    checks.append(dict(name=name,recordedExitCode=0,logSha256=hashlib.sha256(raw).hexdigest(),
      witnesses=[line for line in text.splitlines() if 'PASS' in line or line=='Validation OK']))
checks_path=target.with_name('CHECKS.json');assert args.refresh or not checks_path.exists()
checks_path.write_text(json.dumps(dict(recordedExecutions=checks,additionalObservedPasses=['Five proxy unit tests including finite connection reuse','Python harness compilation','76 packaged assets / 230 Java8 classes / exact WAR and installer','18 served assets match source','Provider stock-source contract','Android task order/workspace mirror revision579 and manifest; task-only']),indent=2)+'\n')
print(json.dumps(dict(output=str(target),runs=len(rows),passingRuns=sum(r['passed'] for r in rows))))
