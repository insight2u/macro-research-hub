#!/usr/bin/env python3
"""json-validity-gate: staged JSON 파일(커밋 대상)의 파싱 유효성 검사.

배포 전 사고 재발 방지(2026-12-09 section-catalog.json 구분자 누락 사고).
git diff --cached --name-only 기준으로 staged *.json / *.js 데이터 파일 중
JSON 문법 대상을 전수 파싱한다. 통과 못 하면 exit 1.
"""
import json
import subprocess
import sys

def staged_files():
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [line.strip() for line in out.splitlines() if line.strip()]

def main():
    failures = []
    checked = []
    for path in staged_files():
        if not path.endswith(".json"):
            continue
        try:
            with open(path, encoding="utf-8") as f:
                json.load(f)
            checked.append(path)
        except Exception as exc:
            failures.append((path, exc))
    for path, exc in failures:
        print(f"[json-validity-gate] FAIL {path}: {exc}")
    if failures:
        sys.exit(1)
    print(f"[json-validity-gate] OK ({len(checked)} staged json 파일 검증)")

if __name__ == "__main__":
    main()
