#!/usr/bin/env python3
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'README.md',
    'caveman/SKILL.md',
    'benchmarks/prompts.json',
    'benchmarks/run.py',
    '.claude-plugin/plugin.json',
    '.claude-plugin/marketplace.json',
]

for rel in REQUIRED:
    path = ROOT / rel
    if not path.exists():
        print(f'missing required path: {rel}', file=sys.stderr)
        raise SystemExit(1)

for rel in ['benchmarks/prompts.json', '.claude-plugin/plugin.json', '.claude-plugin/marketplace.json']:
    with (ROOT / rel).open('r', encoding='utf-8') as fh:
        json.load(fh)

print('validation_ok')
