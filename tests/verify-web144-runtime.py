"""Read-only final WEB-144 exact-runtime/stock/idle verification."""
import hashlib,importlib.util,json,shlex
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration()
previous=json.loads((ROOT.parent/'../workspace/opensagetv-vibe-android-client/output/results/AUDIO-009/FIELD_SERVER_FINAL.json').read_text())
expected=dict(previous['unchangedRuntimeHashes'])
expected.update({'/opt/sagetv/server/JARs/'+name:value for name,value in previous['jarHashes'].items()})
assert expected['/opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war']==hashlib.sha256((ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war').read_bytes()).hexdigest()
with C.ssh(cfg) as client:
    name=shlex.quote(cfg['unraid_container_name'])
    protected=C.remote(client,'docker exec -w /opt/sagetv/server '+name+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256')
    lines=C.remote(client,'docker exec '+name+' sha256sum '+' '.join(shlex.quote(p) for p in expected)).splitlines()
actual={line.split()[1]:line.split()[0] for line in lines}
activity=C.activity(cfg)
sockets=C.request(cfg,'/SageTVWebPlayer/socket/capabilities')
passed=actual==expected and protected.count(': OK')==20 and activity.get('safeToRestart') is True and sockets['activeSockets']==0 and sockets['activeWriters']==0
report={'task':'WEB-144','passed':passed,'readOnly':True,'checkedUtc':datetime.now(timezone.utc).isoformat(),
        'comparisonBaseline':'Android AUDIO-009/FIELD_SERVER_FINAL.json (same installed runtime)',
        'stockFilesVerified':protected.count(': OK'),'runtimeHashes':actual,'runtimeHashesUnchanged':actual==expected,
        'activity':activity,'socketState':sockets,'noInstallOrRestart':True}
target=ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-144/FINAL_STATE.json'
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if passed else 1)
