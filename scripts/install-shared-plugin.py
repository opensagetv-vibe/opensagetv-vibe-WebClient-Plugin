#!/usr/bin/env python3
"""Install one reviewed shared-plugin snapshot through stock SageTV's plugin manager."""
import argparse
import importlib.util
import json
import shlex
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--plugin-id', choices=['OpenSageTVVibeCoreMCPPlugin'], required=True)
    parser.add_argument('--version', required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    args = parser.parse_args()
    if args.receipt.exists():
        raise SystemExit('Unique receipt required; inspect the existing job, never replay it')
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    cfg = C.configuration()
    if cfg['address'] != '192.168.10.232':
        raise SystemExit('Exact stock .232 test server required')
    result = {'pluginId': args.plugin_id, 'expectedVersion': args.version, 'passed': False}

    def call(action, **fields):
        return C.request(cfg, '/v1/control', {'action': action, **fields}, mcp=True)

    try:
        result['activityBefore'] = C.activity(cfg)
        if not result['activityBefore'].get('safeToRestart'):
            raise RuntimeError('Active recording/client prevents this install')
        with C.ssh(cfg) as ssh:
            name = shlex.quote(cfg['unraid_container_name'])
            verify = 'docker exec -w /opt/sagetv/server ' + name + ' sha256sum -c .sagetv-gpu-stock/protected.sha256'
            result['stockBefore'] = C.remote(ssh, verify)
            if result['stockBefore'].count(': OK') != 20:
                raise RuntimeError('Stock protected-file verification failed')
            info = call('plugin.inspect', plugin_id=args.plugin_id, refresh='true')
            result['catalog'] = info
            if info['version'] != args.version or not info['compatible']:
                raise RuntimeError('Exact reviewed catalog version unavailable')
            if info.get('installedVersion') == args.version:
                raise RuntimeError('Version already installed; inspect it, do not replay')
            job = call('plugin.install', plugin_id=args.plugin_id, expected_version=args.version,
                       catalog_checkpoint=info['catalogCheckpoint'], confirm='true')
            result['job'] = job
            args.receipt.write_text(json.dumps(result, indent=2))
            deadline = time.monotonic() + 180
            while not job['terminal']:
                if time.monotonic() > deadline:
                    raise RuntimeError('Job still running; inspect original job, never replay')
                time.sleep(2)
                job = call('plugin.install_status', job_id=job['jobId'])
                result['job'] = job
            if job['phase'] not in ('complete', 'restart_required'):
                raise RuntimeError('Plugin manager failed: ' + job['phase'])
            result['activityBeforeRestart'] = C.activity(cfg)
            if not result['activityBeforeRestart'].get('safeToRestart'):
                raise RuntimeError('Activity changed; installed plugin pending restart')
            if C.remote(ssh, verify) != result['stockBefore']:
                raise RuntimeError('Protected stock files changed')
            result['restartSubmitted'] = True
            args.receipt.write_text(json.dumps(result, indent=2))
            C.remote(ssh, 'docker restart --time 20 ' + name)
            deadline = time.monotonic() + 120
            while True:
                try:
                    result['activityAfter'] = C.activity(cfg)
                    if result['activityAfter'].get('ok'):
                        break
                except Exception:
                    pass
                if time.monotonic() > deadline:
                    raise RuntimeError('Restart readiness pending; do not repeat restart')
                time.sleep(2)
            result['installed'] = call('plugin.inspect', plugin_id=args.plugin_id)
            if result['installed']['installedVersion'] != args.version:
                raise RuntimeError('Expected installed version not loaded')
            result['stockAfter'] = C.remote(ssh, verify)
            if result['stockAfter'] != result['stockBefore']:
                raise RuntimeError('Stock protected-file inventory changed')
            result['passed'] = True
    finally:
        args.receipt.write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps({key: result.get(key) for key in ('passed', 'expectedVersion', 'restartSubmitted')}))


if __name__ == '__main__':
    main()
