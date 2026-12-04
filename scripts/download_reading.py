#!/usr/bin/env python3
"""Download public reading copies locally; do not commit without rights review."""
import json
from pathlib import Path
import urllib.request
import hashlib
import sys
ROOT = Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / 'references/catalog.json').read_text())
failed = 0
for item in entries:
    dest = ROOT / 'topics' / item['topic'] / 'papers' / item['file']
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        request = urllib.request.Request(item['url'], headers={'User-Agent': 'RoboticsResearchLab/1.0 (personal reading)'})
        with urllib.request.urlopen(request, timeout=45) as response:
            data = response.read(100_000_001)
        if len(data) > 100_000_000 or not data.startswith(b'%PDF-'):
            raise ValueError('Not a PDF or exceeds 100 MB')
        tmp = dest.with_suffix('.tmp')
        tmp.write_bytes(data)
        tmp.replace(dest)
        print(f'{dest.relative_to(ROOT)}: {len(data)} bytes; SHA256 {hashlib.sha256(data).hexdigest()}')
    except Exception as exc:
        failed += 1
        print(f'FAILED {item["title"]}: {exc}', file=sys.stderr)
raise SystemExit(1 if failed else 0)
