#!/usr/bin/env python3
"""Ticker freshness gate: block a publish when the market ticker is stale.

Reads the KOSPI item of the .nr-ribbon ticker in index.html and compares its
"YYYY-MM-DD KR close" date with the expected latest KR trading day
(weekday calendar; after 15:40 KST on a weekday that day counts, otherwise
the previous weekday).

Korean market holidays are not modeled. On the first publish after a holiday,
run with TICKER_GATE_SKIP=1 (document why in the commit message) or update the
ticker first. A ticker date NEWER than expected (clock skew, test) also fails.
"""
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))
ROOT = Path(__file__).resolve().parent.parent


def expected_kr_close(now: datetime) -> str:
    d = now.date()
    if now.weekday() < 5 and (now.hour, now.minute) >= (15, 40):
        return d.isoformat()
    d -= timedelta(days=1)
    while d.weekday() >= 5:  # Sat/Sun -> back to Friday
        d -= timedelta(days=1)
    return d.isoformat()


def main() -> int:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(
        r'data-series="kospi".*?<small>\s*(\d{4}-\d{2}-\d{2})\s*KR close',
        html,
        re.S,
    )
    if not m:
        print("TICKER GATE FAIL: KOSPI ticker item not found in index.html")
        return 1
    have = m.group(1)
    now = datetime.now(KST)
    want = expected_kr_close(now)
    if os.environ.get("TICKER_GATE_SKIP") == "1":
        print(f"TICKER GATE SKIPPED (env): ticker={have}, expected={want}")
        return 0
    if have != want:
        print(
            "TICKER GATE FAIL: ticker KOSPI close is "
            f"{have}, expected latest KR trading day {want} "
            f"(now {now:%Y-%m-%d %H:%M} KST).\n"
            "Update the .nr-ribbon ticker in index.html (4 copies: top/bottom "
            "ribbon x 2 groups) with verified close figures first.\n"
            "If today follows a KR market holiday, re-run with "
            "TICKER_GATE_SKIP=1 and note the holiday in the commit message."
        )
        return 1
    print(f"TICKER GATE OK: KOSPI close {have} matches expected {want}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
