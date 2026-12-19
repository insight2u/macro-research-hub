#!/usr/bin/env python3
"""Ticker freshness gate: block a publish when the market ticker is stale.

Reads the KOSPI item in each of the four .nr-ribbon groups in index.html and
compares the exact Korean or earlier English market-close label date with the expected latest KR trading day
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

from bs4 import BeautifulSoup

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


CLOSE_LABEL = re.compile(r"(\d{4}-\d{2}-\d{2})\s+(?:한국 정규장 마감|KR close)(?:\s*·\s*[^·]+)?")


def kospi_close(html: str) -> str:
    page = BeautifulSoup(html, "html.parser")
    ribbons = page.select(".nr-ribbon")
    if len(ribbons) != 2:
        raise ValueError(f"expected two ticker ribbons, found {len(ribbons)}")
    copies = []
    for ribbon in ribbons:
        groups = ribbon.select(".nr-ribbon-group")
        if len(groups) != 2:
            raise ValueError(f"expected two groups in a ticker ribbon, found {len(groups)}")
        ribbon_items = ribbon.select('[data-series="kospi"]')
        if len(ribbon_items) != 2:
            raise ValueError(f"expected two KOSPI items in a ribbon, found {len(ribbon_items)}")
        for group in groups:
            items = group.select('[data-series="kospi"]')
            if len(items) != 1:
                raise ValueError(f"expected one KOSPI item per group, found {len(items)}")
            item = items[0]
            stamp = item.find_all("small", recursive=False)
            quoted = item.find_all("b", recursive=False)
            if item.name != "a" or not (item.get("href") or "").startswith("https://") or len(stamp) != 1 or len(quoted) != 1:
                raise ValueError("KOSPI item must have its own source link, quote and close label")
            label = stamp[0].get_text(" ", strip=True)
            match = CLOSE_LABEL.fullmatch(label)
            if not match:
                raise ValueError(f"invalid KOSPI close label: {label!r}")
            date = match.group(1)
            datetime.strptime(date, "%Y-%m-%d")
            value = quoted[0].get_text(" ", strip=True)
            if not re.fullmatch(r"KOSPI\s+\d[\d,]*\.\d{2}\s*·\s*[+−-]?\d+(?:\.\d+)?%",value):
                raise ValueError(f"invalid KOSPI quote: {value!r}")
            copies.append((date,value,item["href"]))
    if len(set(copies)) != 1:
        raise ValueError("the four KOSPI date, quote and source copies do not agree")
    return copies[0][0]


def main() -> int:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    try:
        have = kospi_close(html)
    except ValueError as exc:
        print(f"TICKER GATE FAIL: {exc}")
        return 1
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
