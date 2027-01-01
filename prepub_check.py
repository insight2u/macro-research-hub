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

    ("E_FORMAT_CANON", r'<link rel="canonical" href="https?://[^"]+"', "canonical"),
    ("E_FORMAT_H1", r"<h1>[^<]{5,}</h1>", "h1"),
    ("E_FORMAT_WHY", r'class="[^"]*why-important', "왜 중요한가 블록"),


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

# 기관 단위 판정 (2027-01-02 추가): 같은 기관의 다른 도메인을 독립 출처로 세지 않는다.
BLOG_HOSTS = ("blog.naver.com", "tistory.com", "brunch.co.kr", "medium.com",
              "blogspot.com", "wordpress.com", "velog.io")
MULTI_SUFFIX = ("co.kr", "go.kr", "or.kr", "ac.kr", "ne.kr", "re.kr", "pe.kr", "hs.kr", "ms.kr")
# 기관 하나가 여러 도메인을 쓰는 경우의 대표 이름
INST_ALIASES = {
    "easylaw.go.kr": "법제처", "law.go.kr": "법제처",
    "consumer.go.kr": "한국소비자원", "ccn.go.kr": "한국소비자원", "kca.go.kr": "한국소비자원",
    "krx.co.kr": "한국거래소",
    "bok.or.kr": "한국은행",
    "kosis.kr": "통계청", "kostat.go.kr": "통계청",
    "moef.go.kr": "기획재정부",
    "fhwa.dot.gov": "미 연방고속도로청", "dot.gov": "미 교통부",
    "govinfo.gov": "미 정부출판국", "gpo.gov": "미 정부출판국",
    "congress.gov": "미 의회",
}

# 포털 도메인은 서브도메인이 곧 기관이다 (ecb.europa.eu ≠ economy-finance.ec.europa.eu)
PORTAL_DOMAINS = {"europa.eu", "un.org", "oecd.org", "worldbank.org", "imf.org", "who.int"}

def registrable(host):
    h = host.lower().split(":")[0]
    if h.startswith("www."):
        h = h[4:]
    parts = h.split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in MULTI_SUFFIX:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else h

def is_blog(url):
    h = urlparse(url).netloc.lower()
    return any(h == b or h.endswith("." + b) for b in BLOG_HOSTS)

def institution_of(url):
    """(기관키, 블로그여부). 블로그·개인 발행은 기관으로 세지 않는다."""
    host = urlparse(url).netloc.lower()
    if is_blog(url):
        path = urlparse(url).path.strip("/").split("/")[0]
        return (f"blog:{host}/{path}", True)
    reg = registrable(host)
    if reg in PORTAL_DOMAINS:
        sub = host.replace("www.", "").split(".")[0]
        return (INST_ALIASES.get(f"{sub}.{reg}", f"{sub}.{reg}"), False)
    return (INST_ALIASES.get(reg, reg), False)

def check_net(urls, timeout=12):
    import urllib.request, urllib.parse
    out = {}
    def fetch(u):
        safe = urllib.parse.quote(u, safe=":/?#[]@!$&'()*+,;=%~")
        req = urllib.request.Request(safe, headers={"User-Agent": "Mozilla/5.0 (prepub-check)"}, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    def one(u):
        for attempt in (1, 2):
            try:
                return u, fetch(u)
            except Exception as e:
                code = getattr(e, "code", None)
                if code:
                    return u, code
                if attempt == 2:
                    return u, 0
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

    metas = re.findall(r"<meta\b[^>]*>", html, re.I)
    def meta_ok(attr, val, minlen):
        for m in metas:
            if re.search(r'%s\s*=\s*"%s"' % (attr, re.escape(val)), m, re.I):
                c = re.search(r'content\s*=\s*"([^"]*)"', m, re.I)
                if c and len(c.group(1)) >= minlen:
                    return True
        return False
    is_briefing = profile == "briefing" or bool(re.match(r"^\d{4}-\d{2}-\d{2}\.html$", name))
    len_bar = 1500 if is_briefing else 2000
    if not meta_ok("name", "description", 20):
        F("E_FORMAT_DESC", "meta description 없음")
    if not meta_ok("property", "og:title", 5):
        F("E_FORMAT_OGT", "og:title 없음")
    if not meta_ok("property", "og:description", 10):
        F("E_FORMAT_OGD", "og:description 없음")
    for code, pat, label in REQUIRED:
        if is_briefing and code in ("E_FORMAT_SRC",):
            continue
        if not re.search(pat, html, re.I):
            F(code, f"{label} 없음")
    has_sns = bool(re.search(r'class="[^"]*sns-copy', html, re.I)) or bool(re.search(r"SNS\s*한\s*줄\s*카피", html))
    if not has_sns:
        if profile in ("journal", "innovation") or is_briefing:
            W("W_FORMAT_SNS", "SNS 한 줄 카피 없음(해당 포맷)")
        else:
            F("E_FORMAT_SNS", "SNS 한 줄 카피 없음")
    inline_refs = bool(re.search(r"\[\d+\][^<]{0,80}<a\s|\[\d+\]", html[-6000:])) and bool(re.search(r'<a\s[^>]*href="https?://', html[-6000:]))
    if not is_briefing and not source_block(html) and not inline_refs:
        F("E_FORMAT_SRC", "출처·참고 블록 없음(링크 포함)")

    prose = text_of(html)
    n = len(re.sub(r"\s", "", prose))
    n_space = len(prose)
    if n < len_bar:
        F("E_LEN_SHORT", f"본문 {n}자(공백 제외) / {n_space}자(공백 포함) — 기준 {len_bar:,}자")

    src = source_block(html)
    if not src:
        tail = html[-6000:]
        if re.search(r"\[\d+\]|출처|참고", tail):
            src = tail
    links = re.findall(r'<a[^>]+href="(https?://[^"]+)"', src)
    doms = {domain_of(u) for u in links}
    skip = ("wikipedia.org", "wikimedia.org", "youtube.com", "youtu.be", "commons.wikimedia.org")
    orgs, blogs = set(), set()
    for u in links:
        if any(k in domain_of(u) for k in skip):
            continue
        key, weak = institution_of(u)
        (blogs if weak else orgs).add(key)
    need = 1 if is_briefing else 2
    if not is_briefing and len(orgs) < need:
        detail = f"독립 기관 {len(orgs)}곳(도메인 {len(doms)}곳"
        if blogs:
            detail += f", 블로그 {len(blogs)}곳은 기관으로 세지 않음"
        detail += f") — 독립 출처 {need}곳 미만"
        F("E_SRC_COUNT", detail)
    elif not is_briefing and blogs:
        W("W_SRC_BLOG", f"블로그 출처 {len(blogs)}곳 — 기관 출처로 대체 권장")
    elif not is_briefing and len(orgs) < 2 and not orgs:
        W("W_SRC_WIKI", "출처가 위키 계열에 치우침")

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
            elif st in (404, 410):
                F("E_LINK_DEAD", f"링크 응답 {st}: {u}")
            elif st == 0:
                W("W_LINK_UNREACHABLE", f"응답 없음(시간 초과·차단) — 브라우저로 재확인: {u}")
            elif st >= 500:
                W("W_LINK_5XX", f"서버 오류 {st} — 일시 장애 가능: {u}")
    if net and imgs:
        from urllib.parse import urljoin
        canon_m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        base = canon_m.group(1) if canon_m else None
        targets, unresolved = [], 0
        for u in imgs:
            if u.startswith("data:"):
                continue
            if u.startswith(("http://", "https://")):
                targets.append(u)
            elif base:
                targets.append(urljoin(base, u))
            else:
                unresolved += 1
        if unresolved:
            W("W_IMG_RELBASE", f"상대 경로 이미지 {unresolved}개 — canonical 없음, 확인 불가")
        res = check_net(sorted(set(targets)))
        for u, st in res.items():
            if st in (403, 429):
                W("W_IMG_BLOCK", f"이미지 봇 차단 {st}: {u}")
            elif st in (404, 410):
                F("E_IMG_DEAD", f"이미지 응답 {st}: {u}")
            elif st == 0 or st >= 500:
                W("W_IMG_UNREACHABLE", f"이미지 응답 {st}: {u}")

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
