#!/usr/bin/env python3
"""Fail publication when a newly added hub article lacks the SNS share row.

Audit 2026-12-06: only 15 of 128 December hub articles had a share row; the row
(aside.sns-copy with the facebook sharer + link copy) is required on every new
regular article page. Text-only morning briefings omit sharing at the reader’s request. Checked on files added in the staged diff (backfill handles the
older backlog separately).
"""
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
added=subprocess.check_output(['git','diff','--cached','--name-only','--diff-filter=A'],cwd=ROOT,text=True).splitlines()
bad=[n for n in added if n.endswith('.html') and not n.startswith(('briefing/','journal-monday/','section','index'))
     and Path(ROOT/n).is_file() and 'sns-copy' not in Path(ROOT/n).read_text()]
if bad:
    print('STOP: new article pages without the SNS share row:');[print(' -',n) for n in bad];sys.exit(1)
brief=[n for n in added if n.startswith('briefing/') and n.endswith('.html') and any(k in Path(ROOT/n).read_text() for k in ('sns-copy','facebook.com/sharer','SNS 한 줄 카피'))]
if brief:
    print('STOP: new briefings must omit SNS controls:', *brief);sys.exit(1)
print('PASS: every newly added regular article page carries the SNS share row; new morning briefings omit it.')
