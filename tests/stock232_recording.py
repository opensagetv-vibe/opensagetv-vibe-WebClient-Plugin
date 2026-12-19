"""Own one short .232 growing-recording test via bounded stock MCP."""
import argparse
import importlib.util
import json
import time
import tomllib
import urllib.error
from pathlib import Path

from amd185_growing_rate import request

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT.parent / 'workspace/opensagetv-vibe-WebClient-Plugin'
RECEIPT_DIR = WORK / 'tmp/active/WEB-177'
CFG = tomllib.loads((ROOT.parent / 'workspace/opensagetv-vibe-android-client/persistent/config/firetv.toml').read_text())['servers']['vibe']
assert CFG['address'] == '192.168.10.232'
spec = importlib.util.spec_from_file_location('commission', ROOT / 'opensagetv-vibe-WebClient-Plugin/scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def mcp(action, **fields):
    return request(CFG['core_mcp_base_url'].rstrip('/'), 'Bearer ' + CFG['core_mcp_token'], '/v1/control', {'action': action, **fields})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('start', 'status', 'stop'))
    parser.add_argument('--slot', choices=('1', '2'), default='1')
    parser.add_argument('--channel', choices=('2.1', '5.1'), default='2.1')
    args = parser.parse_args()
    receipt = RECEIPT_DIR / ('stock232-recording.json' if args.slot == '1' else 'stock232-recording-webkit.json')
    if args.action == 'start':
        if receipt.exists():
            raise SystemExit('Existing owned recording receipt; inspect/stop it first')
        commissioned = C.configuration('vibe')
        with C.ssh(commissioned) as ssh:
            stock = C.remote(ssh, 'docker exec -w /opt/sagetv/server sagetvopen-sagetv-server-java11-gpu sha256sum -c .sagetv-gpu-stock/protected.sha256')
            assert stock.count(': OK') == 20, 'Stock protected-file verification failed'
        activity = mcp('server.activity')
        assert activity['safeToRestart'] and activity['recordingCount'] == 0, activity
        guide = mcp('guide.current', offset='0', limit='50')
        now = int(time.time() * 1000)
        matches = [(c, a) for c in guide['channels'] for a in c['currentAirings']
                   if c['number'] == args.channel and a['endMs'] - now > 600000]
        assert len(matches) == 1, matches
        channel, airing = matches[0]
        job = mcp('recording.test', operation='start', airing_id=str(airing['airingId']),
                  expected_checkpoint=airing['checkpoint'], confirm='true')
        assert job['submitted'] and job['airingId'] == airing['airingId'], job
        receipt.parent.mkdir(parents=True, exist_ok=True)
        with receipt.open('x') as stream:
            json.dump({'channel': channel['number'], 'airing': airing, 'job': job}, stream, indent=2)
        print(json.dumps({'jobId': job['jobId'], 'airingId': job['airingId'], 'channel': channel['number']}))
        return
    owned = json.loads(receipt.read_text())
    job = mcp('recording.test', operation='status', job_id=owned['job']['jobId'])
    assert job['airingId'] == owned['airing']['airingId']
    if args.action == 'stop' and not job['stopSubmitted']:
        try:
            job = mcp('recording.test', operation='stop', job_id=job['jobId'], confirm='true')
        except urllib.error.HTTPError as failure:
            print(failure.read().decode('utf-8', 'replace')[:1200])
            raise
    print(json.dumps({'jobId': job['jobId'], 'mediaFileId': job.get('mediaFileId'),
                      'airingId': job['airingId'], 'recording': job.get('recording'),
                      'stopSubmitted': job.get('stopSubmitted')}))


if __name__ == '__main__':
    main()
