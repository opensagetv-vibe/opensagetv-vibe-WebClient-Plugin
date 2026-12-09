"""Explicit stock225 RTX2060 filter matrix; serial owned browser sessions."""
import argparse,itertools,json,subprocess,sys,time
from pathlib import Path
from nvidia_filter_evidence import passed_filter_row_key

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--run-ubuntu225',action='store_true',required=True)
parser.add_argument('--deinterlace',default='auto,on,off')
parser.add_argument('--complete-missing',action='store_true',help='Fresh guarded sessions for only rows without a strict passing witness')
args=parser.parse_args()
policies=args.deinterlace.split(',')
assert policies and all(p in ('auto','on','off') for p in policies)
out=ROOT/'artifacts/active/WEB-156';out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())
summary={'passed':False,'physicalPhone':False,'task':'WEB-156','parent':'STOCK-009','rows':[]}
path=out/(stamp+'-filter-matrix.json')
if args.complete_missing:
    expected=set(itertools.product(('chromium','webkit'),('mpegts','websocket','hls'),('auto','on','off'),('auto','yadif','bwdif')))
    def covered():
        found=set()
        for source in out.glob('*-installed-playback.json'):
            value=json.loads(source.read_text())
            for row in value.get('rows',[]):
                key=passed_filter_row_key(row)
                if key is not None:found.add(key)
        return found
    for engine,mode,policy,filter_name in sorted(expected-covered()):
        label='-'.join((engine,mode,policy,filter_name));log=out/(stamp+'-missing-'+label+'.log')
        print('BEGIN missing '+label,flush=True)
        with log.open('w',encoding='utf-8') as stream:
            result=subprocess.run([sys.executable,str(ROOT/'tests/installed-websocket.py'),'--run-ubuntu225',
                '--task','WEB-156','--engines',engine,'--modes',mode,'--deinterlace',policy,
                '--deinterlace-filter',filter_name,'--quick'],stdout=stream,stderr=subprocess.STDOUT)
        summary['rows'].append({'engine':engine,'mode':mode,'deinterlace':policy,'filter':filter_name,
                                'exitCode':result.returncode,'log':str(log.relative_to(ROOT))})
        path.write_text(json.dumps(summary,indent=2)+'\n')
        print(('PASS ' if result.returncode==0 else 'FAIL ')+'missing '+label,flush=True)
        if result.returncode:print(log.read_text()[-1200:],flush=True)
    summary.update(passed=expected.issubset(covered()),expectedRows=len(expected),qualifiedRows=len(expected&covered()),missing=[list(v) for v in sorted(expected-covered())])
    path.write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({'passed':summary['passed'],'report':str(path.relative_to(ROOT))}),flush=True)
    raise SystemExit(0 if summary['passed'] else 1)
for policy,filter_name in itertools.product(policies,('auto','yadif','bwdif')):
    label=policy+'-'+filter_name
    log=out/(stamp+'-'+label+'.log')
    print('BEGIN '+label,flush=True)
    existing=set(out.glob('*-installed-playback.json'))
    command=[sys.executable,str(ROOT/'tests/installed-websocket.py'),'--run-ubuntu225',
             '--task','WEB-156','--engines','chromium,webkit','--modes','mpegts,websocket,hls',
             '--deinterlace',policy,'--deinterlace-filter',filter_name,'--quick']
    with log.open('w',encoding='utf-8') as stream:
        result=subprocess.run(command,stdout=stream,stderr=subprocess.STDOUT)
    generated=set(out.glob('*-installed-playback.json'))-existing
    row={'deinterlace':policy,'filter':filter_name,'exitCode':result.returncode,
         'log':str(log.relative_to(ROOT)),'reports':[str(p.relative_to(ROOT)) for p in sorted(generated)]}
    row['passed']=result.returncode==0 and len(generated)==1 and all(json.loads(p.read_text())['passed'] for p in generated)
    summary['rows'].append(row)
    path.write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(('PASS ' if row['passed'] else 'FAIL ')+label+' '+','.join(row['reports']),flush=True)
    if not row['passed']:
        # A failed row is retained; next invocation must independently pass
        # the existing activity guard. Never replay an uncertain command.
        print(log.read_text(encoding='utf-8')[-1800:],flush=True)
summary['passed']=all(row['passed'] for row in summary['rows'])
path.write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'passed':summary['passed'],'report':str(path.relative_to(ROOT))}),flush=True)
raise SystemExit(0 if summary['passed'] else 1)
