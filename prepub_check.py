#!/usr/bin/env python3
"""발행 전 기계 검사 (G1) — 결정 #106.

사용법:
  python3 prepub_check.py --dir <초안 HTML 폴더> [--manifest <publication-manifest.json>]
                          [--home <index.html>] [--no-net] [--json out.json]

판정: 종료코드 0 = 전부 통과, 1 = 실패 항목 있음, 2 = 사용법 오류.
각 실패는 코드로 남는다(예: E_FORMAT_TITLE). 경고(W_)는 실패로 치지 않는다.
"""
import argparse, json, os, re, sys, unicodedata
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor

FAILS, WARNS = [], []

REQUIRED = [
    ("E_FORMAT_TITLE", r"<title>[^<]{5,}</title>", "title 태그"),
    ("E_FORMAT_DESC", r'<meta name="description" content="[^"]{20,}"', "meta description"),
    ("E_FORMAT_OGT", r'<meta property="og:title" content="[^"]{5,}"', "og:title"),
    ("E_FORMAT_OGD", r'<meta property="og:description" content="[^"]{10,}"', "og:description"),
    ("E_FORMAT_CANON", r'<link rel="canonical" href="https?://[^"]+"', "canonical"),
    ("E_FORMAT_H1", r"<h1>[^<]{5,}</h1>", "h1"),
    ("E_FORMAT_WHY", r'class="[^"]*why-important', "왜 중요한가 블록"),
    ("E_FORMAT_SNS", r'class="[^"]*sns-copy', "SNS 한 줄 카피"),

    ("E_FORMAT_FOOT", r"<footer", "footer"),
]

ALLOWED_CHAIR = re.compile(
    r"(국회의장|정책위의장|본회의장|회의장|위원회 의장|워킹그룹[^.]{0,10}의장|의장으로|의장직|공동의장)"
)

def text_of(html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&nbsp;?", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def source_block(html):
    blocks = re.findall(r"<(ul|ol)[^>]*>(.*?)</\1>", html, re.S | re.I)
    if blocks:
        best = max((b[1] for b in blocks), key=lambda u: len(re.findall(r"<a\s", u)))
        if re.search(r"출처|참고|자료", best) or len(re.findall(r"<a\s", best)) >= 2:
            return best
    m = re.search(r'<(ul|ol|section|div)[^>]*class="[^"]*(reference|source|refs|출처)[^"]*"[^>]*>(.*?)</\1>', html, re.S | re.I)
    if m:
        return m.group(3)
    m = re.search(r"<p[^>]*class=\"meta\"[^>]*>\s*(출처|참고)[^<]*(?:<a[^>]*>.*?</a>[^<]*)*</p>", html, re.S | re.I)
    return m.group(0) if m else ""

def domain_of(url):
    h = urlparse(url).netloc.lower()
    return h[4:] if h.startswith("www.") else h

def check_net(urls, timeout=12):
    import urllib.request
    out = {}
    def one(u):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (prepub-check)"}, method="GET")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return u, r.status
        except Exception as e:
            code = getattr(e, "code", None)
            return u, code or 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for u, s in ex.map(one, urls):
            out[u] = s
    return out

def check_file(path, manifest, home, net, profile="hub"):
    html = open(path, encoding="utf-8", errors="replace").read()
    name = os.path.basename(path)
    fails, warns = [], []
    def F(code, msg): fails.append((code, msg))
    def W(code, msg): warns.append((code, msg))

    is_briefing = profile == "briefing" or bool(re.match(r"^\d{4}-\d{2}-\d{2}\.html$", name))
    len_bar = 1500 if is_briefing else 2000
    for code, pat, label in REQUIRED:
        if is_briefing and code in ("E_FORMAT_SNS", "E_FORMAT_SRC"):
            continue
        if code == "E_FORMAT_SNS" and profile in ("journal", "innovation"):
            if not re.search(pat, html, re.I):
                W("W_FORMAT_SNS", "SNS 한 줄 카피 없음(저널·이노베이션 포맷)")
            continue
        if not re.search(pat, html, re.I):
            F(code, f"{label} 없음")
    if not is_briefing and not source_block(html):
        F("E_FORMAT_SRC", "출처·참고 블록 없음(링크 포함)")

    prose = text_of(html)
    n = len(re.sub(r"\s", "", prose))
    n_space = len(prose)
    if n < len_bar:
        F("E_LEN_SHORT", f"본문 {n}자(공백 제외) / {n_space}자(공백 포함) — 기준 {len_bar:,}자")

    src = source_block(html)
    links = re.findall(r'<a[^>]+href="(https?://[^"]+)"', src)
    doms = {domain_of(u) for u in links}
    inst = {d for d in doms if "wikipedia.org" not in d and "wikimedia.org" not in d and "youtube.com" not in d}
    need = 1 if is_briefing else 2
    if not is_briefing and len(doms) < need and len(inst) < need:
        F("E_SRC_COUNT", f"출처 도메인 {len(doms)}곳(기관 {len(inst)}곳) — 독립 출처 {need}곳 미만")
    elif len(inst) < 2:
        W("W_SRC_WIKI", f"출처가 위키 계열에 치우침 (기관 {len(inst)}곳: {sorted(inst)})")

    for bad, code in (("thumb.wikimedia.org", "E_IMG_THUMBHOST"), ("Special:FilePath", "E_IMG_SPECIALPATH")):
        if bad in html:
            F(code, f"이미지 경로 규칙 위반: {bad}")

    imgs = re.findall(r'<img[^>]+src="([^"]+)"', html)
    figs = re.findall(r"<figure[^>]*>(.*?)</figure>", html, re.S | re.I)
    for f in figs:
        if not re.search(r"<figcaption", f, re.I):
            F("E_IMG_NOCAP", "figure에 figcaption 없음")
            continue
        cap = text_of(re.search(r"<figcaption[^>]*>(.*?)</figcaption>", f, re.S | re.I).group(1))
        is_video = bool(re.search(r"<iframe|youtube", f, re.I))
        pat = r"(영상|출처|채널|임베드)" if is_video else r"(사진|작가|촬영|CC BY|CC0|퍼블릭 도메인|공용|자료\s*사진|도표|자체 제작)"
        if not re.search(pat, cap):
            F("E_IMG_NOCRED", f"캡션에 저작자·라이선스·자료 표기 없음: {cap[:40]}")

    for m in re.finditer(r"의장", prose):
        s = max(0, m.start() - 20); e = min(len(prose), m.end() + 20)
        ctx = prose[s:e]
        if not ALLOWED_CHAIR.search(ctx):
            F("E_CHAIR", f"호칭 노출 의심: …{ctx}…")
        else:
            W("W_CHAIR_OK", f"공식 직함: …{ctx}…")

    if manifest:
        slug = name
        rows = manifest.get("items", [])
        row = next((r for r in rows if (r.get("url") or "").endswith(slug)), None)
        if not row:
            F("E_REG_MANIFEST", "발행대장(publication-manifest)에 이 기사 행이 없음")
        else:
            t = re.search(r"<title>(.*?)</title>", html, re.S)
            if t:
                ttl = unicodedata.normalize("NFC", t.group(1)).split("|")[0].strip()
                mt = unicodedata.normalize("NFC", (row.get("title") or "")).strip()
                if mt and mt[:12] not in ttl:
                    W("W_REG_TITLE", f"매니페스트 제목과 기사 title 불일치: '{mt[:24]}' vs '{ttl[:24]}'")
    if home is not None:
        t = re.search(r"<title>(.*?)</title>", html, re.S)
        if t:
            ttl = t.group(1).split("|")[0].strip()
            if ttl and ttl not in home:
                W("W_REG_HOME", "홈(index.html)에 이 기사 제목이 없음 — 카드 미등재 또는 옛 제목")

    ext = sorted({u for u in re.findall(r'href="(https?://[^"]+)"', html) if "insight2u.github.io" not in u})
    if net and ext:
        res = check_net(ext)
        for u, st in res.items():
            if st in (403, 429) or 400 <= st < 500 and st not in (404, 410):
                W("W_LINK_BLOCK", f"봇 차단/제한 응답 {st}: {u}")
            elif st == 0 or st in (404, 410) or st >= 500:
                F("E_LINK_DEAD", f"링크 응답 {st}: {u}")
    if net and imgs:
        res = check_net(sorted(set(imgs)))
        for u, st in res.items():
            if st in (403, 429):
                W("W_IMG_BLOCK", f"이미지 봇 차단 {st}: {u}")
            elif st == 0 or st >= 400:
                F("E_IMG_DEAD", f"이미지 응답 {st}: {u}")

    return {"file": name, "chars": n, "chars_with_space": n_space, "fails": fails, "warns": warns}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--manifest")
    ap.add_argument("--home")
    ap.add_argument("--no-net", action="store_true")
    ap.add_argument("--profile", default="hub", choices=["hub", "journal", "innovation", "briefing"],
                    help="매체별 형식 기준: hub=전체 요구, journal/innovation=SNS 카피는 경고, briefing=간략")
    ap.add_argument("--json")
    a = ap.parse_args()

    manifest = json.load(open(a.manifest, encoding="utf-8")) if a.manifest else None
    home = open(a.home, encoding="utf-8", errors="replace").read() if a.home else None
    files = sorted(f for f in os.listdir(a.dir) if f.endswith(".html"))
    if not files:
        print("검사할 HTML이 없습니다.", file=sys.stderr); return 2

    results, seen = [], {}
    for f in files:
        r = check_file(os.path.join(a.dir, f), manifest, home, not a.no_net, a.profile)
        results.append(r)
        seen.setdefault(r["file"], []).append(1)
    titles = {}
    for f in files:
        h = open(os.path.join(a.dir, f), encoding="utf-8", errors="replace").read()
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        if t:
            key = t.group(1).split("|")[0].strip()
            if key in titles:
                results[[x["file"] for x in results].index(f)]["fails"].append(("E_DUP_TITLE", f"제목 중복: {key[:30]} ↔ {titles[key]}"))
            titles[key] = f

    bad = [r for r in results if r["fails"]]
    for r in results:
        mark = "FAIL" if r["fails"] else ("WARN" if r["warns"] else "PASS")
        print(f"[{mark}] {r['file']} ({r['chars']}자)")
        for c, m in r["fails"]: print(f"    ✗ {c}: {m}")
        for c, m in r["warns"]: print(f"    · {c}: {m}")
    print(f"\n총 {len(results)}편 · 통과 {len(results)-len(bad)} · 실패 {len(bad)}")
    if a.json:
        json.dump({"results": results}, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
