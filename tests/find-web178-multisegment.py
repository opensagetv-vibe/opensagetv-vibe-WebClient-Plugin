#!/usr/bin/env python3
"""Read-only exact stock-server inventory for an existing multi-file WEB-178 source."""
import importlib.util
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', root / 'scripts/commission-mobile.py')
commission = importlib.util.module_from_spec(spec)
spec.loader.exec_module(commission)
cfg = commission.configuration('vibe')
rows = commission.request(cfg, '/SageTVWebPlayer/api/recordings?limit=500').get('recordings', [])
found = []
for item in rows:
    if item.get('recording') or not isinstance(item.get('id'), int):
        continue
    try:
        media = commission.request(cfg, '/SageTVWebPlayer/api/media?id=' + str(item['id']))
    except RuntimeError:
        continue
    if media.get('segments', 0) >= 2:
        found.append({'id': item['id'], 'segments': media['segments'],
                      'durationMs': media.get('durationMs')})
        if len(found) >= 5:
            break
print(json.dumps({'checked': len(rows), 'found': found}))
