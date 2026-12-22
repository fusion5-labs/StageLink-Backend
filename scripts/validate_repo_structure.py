#!/usr/bin/env python3
"""Inspect initial scaffold or validate all preserved original source files."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', choices=['base','full'], default='full')
    args = ap.parse_args()
    required = [
        'README.md', 'MEMBER_SCOPE.md', 'CONTRIBUTING.md',
        'backend/package.json', 'backend/package-lock.json',
        'backend/api/src/app.ts', 'backend/worker/src/main.ts',
        'backend/prisma/schema.prisma', '.github/workflows/backend.yml',
        'infra/compose.backend.yml', 'docs/team/GIT_WORKFLOW_SINHALA.md',
        'scripts/show_git_changes.sh',
    ]
    missing = [p for p in required if not (ROOT/p).is_file()]
    if missing:
        print('ERROR missing scaffold paths:', ', '.join(missing))
        return 2
    if args.stage == 'base':
        print('PASS: foundational GitHub repository layout present. Feature modules may not be integrated yet.')
        return 0
    manifest = json.loads((ROOT/'docs/validation/ORIGINAL_SOURCE_SHA256.json').read_text())['files']
    missing = [p for p in manifest if not (ROOT/p).is_file()]
    if missing:
        print('ERROR missing original source paths:', missing[:30]);return 2
    mismatched = [p for p,expected in manifest.items() if p != 'README.md' and sha((ROOT/p).read_bytes()) != expected]
    if mismatched:
        print('ERROR original source changed:',mismatched[:30]);return 2
    if sha((ROOT/'docs/reference/README_FROM_UPLOADED_SOURCE.md').read_bytes()) != manifest['README.md']:
        print('ERROR original README backup does not match source');return 2
    if (ROOT/'README.md').read_bytes() == (ROOT/'docs/reference/README_FROM_UPLOADED_SOURCE.md').read_bytes():
        print('WARNING: README matches the original rather than the GitHub-ready presentation.')
    print('PASS:',len(manifest),'original paths present;',len(manifest)-1,
          'original file hashes unchanged; exact original README backed up.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
