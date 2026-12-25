#!/usr/bin/env python3
"""Validate a scoped ledger update before the standard checked push.

For a publish or its first-public verification, preserve all unrelated rows
and protected morning counts. Normal title and format gates always run first.
"""
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
import json, subprocess, sys
from bs4 import BeautifulSoup

scope=json.loads(Path(sys.argv[1]).read_text());rev=scope['base']
if len(rev)!=40 or any(c not in '0123456789abcdef' for c in rev):raise SystemExit('invalid comparison commit')
subprocess.run(['git','merge-base','--is-ancestor',rev,'HEAD'],check=True)
base_paths={'assets/data/publication-manifest.json','journal-monday/assets/data/publication-manifest.json'}
if 'ds_brief_same_slot_refresh' in scope:
 from hashlib import sha256
 assert set(scope)=={'base','ds_brief_same_slot_refresh'}
 q=scope['ds_brief_same_slot_refresh']; assert set(q)=={'day','modified_at','paths'}; day=q['day']; stamp=q['modified_at']; dt=datetime.fromisoformat(stamp); assert dt.tzinfo and dt.date().isoformat()==day
 f=f'briefing/{day}.html'; l='assets/data/publication-manifest.json'; jm='journal-monday/assets/data/publication-manifest.json'; url='https://insight2u.github.io/macro-research-hub/'+f
 paths={f,l,'index.html','section.html','assets/data/section-catalog.json','assets/data/knowledge-items.js','assets/data/section-home.js','assets/data/section-navigation.js','scripts/scoped-publication-ledger.py'}
 assert set(q['paths'])==paths and set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())==paths
 assert all(sha256(Path(p).read_bytes()).hexdigest()==q['paths'][p] for p in paths)
 prev=lambda p:subprocess.check_output(['git','show',rev+':'+p]); old=json.loads(prev(l)); new=json.loads(Path(l).read_bytes()); assert old['date']==day and Path(jm).read_bytes()==prev(jm)
 r=next(a for a in old['items'] if a['url']==url); assert r['edition']=='briefing' and r['status']=='published_verified' and r['verified_at']==r['published_at'] and r['evidence_url']==url
 r['modified_at']=stamp; old['updated_at']=max(old['updated_at'],stamp); old['last_content_modified_at']=max(old['last_content_modified_at'],stamp); assert new==old
 pre=BeautifulSoup(prev(f),'html.parser'); post=BeautifulSoup(Path(f).read_bytes(),'html.parser'); assert post.select_one('link[rel=canonical]')['href']==url and post.h1.get_text()==pre.h1.get_text() and not post.select('main img,main iframe,main video,.sns-copy')
 assert post.select_one('meta[property="article:modified_time"]')['content']==stamp
 for s in ('#nr-daily-cartoon','#macro-article-board','.nr-ribbon-page-top'):
  assert str(BeautifulSoup(prev('index.html'),'html.parser').select_one(s))==str(BeautifulSoup(Path('index.html').read_bytes(),'html.parser').select_one(s))
 print('PASS same-slot DailyShot briefing refresh, original first-public time, unrelated rows and coverage, Journal Monday, cartoon and ribbon unchanged');sys.exit(0)
if 'briefing_share_correction' in scope:
 from hashlib import sha256
 assert set(scope)=={'base','briefing_share_correction'}
 q=scope['briefing_share_correction']; t=q['modified_at']; assert datetime.fromisoformat(t).tzinfo is not None
 f='briefing/2026-12-21.html'; u='https://insight2u.github.io/macro-research-hub/'+f; l='assets/data/publication-manifest.json'
 expected={f,l,'scripts/share-row-gate.py','scripts/scoped-publication-ledger.py'}
 diff=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines()); assert diff==expected and set(q['sha'])==expected
 assert all(sha256(Path(p).read_bytes()).hexdigest()==q['sha'][p] for p in expected)
 old=lambda p:subprocess.check_output(['git','show',rev+':'+p]); before=json.loads(old(l)); a=next(r for r in before['items'] if r['url']==u); assert a['published_at']==a['verified_at']=='2026-12-21T02:44:15+09:00' and a['evidence_url']==u; a['modified_at']=before['updated_at']=before['last_content_modified_at']=t; assert before==json.loads(Path(l).read_text())
 oldpage=BeautifulSoup(old(f),'html.parser'); page=BeautifulSoup(Path(f).read_bytes(),'html.parser'); [z.decompose() for z in oldpage.select('.sns-copy')]; assert str(oldpage.main)==str(page.main) and not page.select('.sns-copy'); assert page.select_one('meta[property="article:modified_time"]')['content']==t
 print('PASS briefing-only sharing removal, unchanged editorial text, first public times, and all other ledger rows');sys.exit(0)
if 'ds_brief_refresh' in scope:
 assert set(scope)=={'base','ds_brief_refresh'}; q=scope['ds_brief_refresh']; assert set(q)=={'url','modified_at','hashes'}; u=q['url']; t=q['modified_at']; prefix='https://insight2u.github.io/macro-research-hub/'; f='briefing/2026-12-20.html'; l='assets/data/publication-manifest.json'; j='journal-monday/assets/data/publication-manifest.json'; assert u==prefix+f and datetime.fromisoformat(t).tzinfo is not None
 paths={f,l,j,'index.html','section.html','assets/data/section-catalog.json','assets/data/knowledge-items.js','assets/data/section-home.js','assets/data/section-navigation.js'}; assert set(q['hashes'])==paths
 from hashlib import sha256
 assert all(sha256(Path(x).read_bytes()).hexdigest()==q['hashes'][x] for x in paths)
 expected=(paths-{j})|{'scripts/scoped-publication-ledger.py'}; diff=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines()); assert diff==expected,(diff,expected)
 prior=json.loads(subprocess.check_output(['git','show',rev+':'+l])); a=next(x for x in prior['items'] if x['url']==u); assert a['status']=='published_verified' and a['edition']=='briefing' and a['published_at']==a['verified_at']=='2026-12-20T02:37:01+09:00'; a['modified_at']=t; prior['updated_at']=prior['last_content_modified_at']=t; assert json.loads(Path(l).read_text())==prior; assert Path(j).read_bytes()==subprocess.check_output(['git','show',rev+':'+j]); doc=BeautifulSoup(Path(f).read_text(),'html.parser'); assert doc.select_one('link[rel=canonical]')['href']==u and not doc.select('main img,main iframe,main video') and doc.select_one('meta[property="article:modified_time"]')['content']==t
 print('PASS: December 20 briefing weather refresh only, first-public timestamp, all other ledger rows and counts kept');sys.exit(0)
if 'supplemental_batch' in scope:
 assert set(scope)=={'base','supplemental_batch'}
 batch=scope['supplemental_batch']; assert set(batch)=={'manifest','phase','articles'} and batch['manifest']=='assets/data/publication-manifest.json' and batch['phase'] in ('stage','verify')
 f=batch['manifest']; before=json.loads(subprocess.check_output(['git','show',rev+':'+f])); after=json.loads(Path(f).read_text()); plans=batch['articles']; phase=batch['phase']
 assert isinstance(plans,dict) and 2<=len(plans)<=20
 prefix='https://insight2u.github.io/macro-research-hub/'
 ids=lambda document:{r['url']:r for r in document['items']}; old=ids(before); new=ids(after)
 assert len(old)==len(before['items']) and len(new)==len(after['items'])
 assert [x for x in before['items'] if x['url'] not in plans]==[x for x in after['items'] if x['url'] not in plans]
 stage=phase=='stage'; assert set(new)==(set(old)|set(plans) if stage else set(old)); assert (set(plans).isdisjoint(old) if stage else set(plans)<=set(old))
 for url,section in plans.items():
  row=new[url]; slug=url.removeprefix(prefix)
  assert url.startswith(prefix) and '/' not in slug and slug.startswith(before['date']+'-') and slug.endswith('-ko.html')
  assert row['id']==Path(slug).stem and row['date']==before['date'] and row['section']==section and row['language']=='ko' and row['channel']=='web' and row['edition']=='extra' and row['publish_bucket']=='after_cutoff_extra'
  assert BeautifulSoup(Path(slug).read_text(),'html.parser').select_one('link[rel=canonical]')['href']==url
  assert datetime.fromisoformat(row['modified_at']).tzinfo is not None
  if stage:
   assert row['status']=='publish_in_progress' and not {'published_at','verified_at','evidence_url'}.intersection(row)
  else:
   t=datetime.fromisoformat(row['published_at']); assert t.tzinfo is not None and str(t.date())==before['date']
   assert old[url]['status']=='publish_in_progress' and row==dict(old[url],status='published_verified',published_at=row['published_at'],verified_at=row['published_at'],evidence_url=url)
 n=len(plans) if stage else 0; totals={'article_topics','article_pages'}; counters={'article_topics','article_topics_published','article_pages_published'}
 assert set(before)==set(after)
 assert all(before[k]==after[k] for k in before if k not in {'items','indexed_totals','updated_at','last_content_modified_at','daily_reader_coverage','targets'})
 assert after['indexed_totals']=={k:v+n if k in totals else v for k,v in before['indexed_totals'].items()}
 assert after['targets']=={k:v+n if k in counters else v for k,v in before['targets'].items()}
 coverage=before['daily_reader_coverage']; assert after['daily_reader_coverage']==dict(coverage,after_cutoff_extra=coverage['after_cutoff_extra']+n)
 assert datetime.fromisoformat(after['updated_at']).tzinfo is not None
 expected_content=max(new[u]['modified_at'] for u in plans) if stage else before['last_content_modified_at']; assert after['last_content_modified_at']==expected_content
 print(f'PASS: supplemental batch {phase}; {len(plans)} articles, prior {len(old)} current {len(new)}, unrelated rows and morning counts preserved')
 sys.exit(0)
# Add immediately before the legacy single-scope validation, only at the release checkpoint.
if 'regular_issue' in scope:
 assert set(scope)=={'base','regular_issue'}
 q=scope['regular_issue']; assert set(q)=={'phase','day','articles'} and q['phase'] in {'stage','verify'}
 phase=q['phase']; day=q['day']; stage=phase=='stage'; datetime.fromisoformat(day)
 f='assets/data/publication-manifest.json'; before=json.loads(subprocess.check_output(['git','show',rev+':'+f])); after=json.loads(Path(f).read_text()); plan=q['articles']; assert after['date']==day and (before['date']<day if stage else before['date']==day)
 assert set(before)==set(after)
 assert all(before[k]==after[k] for k in before if k not in {'items','date','targets','indexed_totals','daily_reader_coverage','release_state','last_content_modified_at','updated_at'})
 jm='journal-monday/assets/data/publication-manifest.json'; assert Path(jm).read_bytes()==subprocess.check_output(['git','show',rev+':'+jm])
 prefix='https://insight2u.github.io/macro-research-hub/'; urls=set(plan); n=len(urls)
 briefings=sum(x['edition']=='briefing' for x in plan.values()); assert briefings in (0,1) and n-briefings==19
 assert [x for x in before['items'] if x['url'] not in urls]==[x for x in after['items'] if x['url'] not in urls]
 assert len(after['items'])==len(before['items'])+(n if stage else 0)
 assert {x['url'] for x in after['items'] if x['date']==day}==urls
 old={x['url']:x for x in before['items'] if x['url'] in urls}; rr={x['url']:x for x in after['items'] if x['url'] in urls}
 assert len(rr)==n and (not old if stage else set(old)==urls)
 from hashlib import sha256
 for u,a in plan.items():
  assert set(a)=={'filename','section','edition','sha256'} and a['edition'] in {'daily','briefing'}
  path=a['filename']; assert u==prefix+path and (path==f'briefing/{day}.html' if a['edition']=='briefing' else path.startswith(day+'-') and path.endswith('-ko.html') and '/' not in path)
  row=rr[u]; k=f'{day}-morning-briefing' if a['edition']=='briefing' else Path(path).stem
  assert row['id']==k and row['section']==a['section'] and row['edition']==a['edition'] and row['date']==day and row['language']=='ko' and row['channel']=='web'
  assert sha256(Path(path).read_bytes()).hexdigest()==a['sha256']; d=BeautifulSoup(Path(path).read_bytes(),'html.parser'); assert d.select_one('link[rel=canonical]')['href']==u
  if day=="2026-12-22" and a['edition']=='briefing':
   assert not d.select('.sns-copy, main img, main iframe, main video, main table'), "Briefing is text-only and non-sharing"
  else:
   assert len(d.select('main .sns-copy'))==1
  meta=d.select('meta[property="article:published_time"]')
  if day in {"2026-12-21", "2026-12-22"}:
   assert not meta, "First reader observation lives only in the issue ledger"
  else:
   assert len(meta)==1
   ts=datetime.fromisoformat(meta[0]['content']); assert ts.tzinfo is not None and str(ts.date())==day
  assert not d.select_one('meta[name="dailyshot-preview"], meta[name="dailyshot-preview-only"]') and not any('noindex' in (r.get('content') or '').lower() for r in d.select('meta[name="robots"]')) and '비공개 편집 시안' not in d.get_text()
  mod=datetime.fromisoformat(row['modified_at']); assert mod.tzinfo is not None
  if stage:
   assert row['status']=='published' and not {'published_at','verified_at','evidence_url'}&set(row)
  else:
   t=datetime.fromisoformat(row['published_at']); assert t.tzinfo is not None and str(t.date())==day and old[u]['status']=='published'
   assert row==dict(old[u],status='published_verified',published_at=row['published_at'],verified_at=row['published_at'],evidence_url=u)
 assert after['targets']==dict(before['targets'],article_topics_published=n,article_pages_published=n,article_topics_prepared=n,article_pages_prepared=n)
 assert after['indexed_totals']==dict(before['indexed_totals'],article_topics=len(after['items']),article_pages=len({x['url'].split('#')[0] for x in after['items']}))
 assert after['daily_reader_coverage']==dict(date=day,regular=n-briefings,extra=0,briefing=briefings,after_cutoff_extra=0)
 assert after['last_content_modified_at']==max(r['modified_at'] for r in rr.values())
 assert after['release_state']==('published_pending_reader_verification' if stage else 'published_verified')
 assert after['updated_at']==max(r['modified_at' if stage else 'published_at'] for r in rr.values())
 print(f'PASS: regular issue {phase}, {n-briefings} regular and {briefings} briefing, unrelated rows and previous issue history preserved')
 sys.exit(0)
if 'journal_regular_batch' in scope:
 assert set(scope)=={'base','journal_regular_batch'}
 p=scope['journal_regular_batch']; assert set(p)=={'day','phase','pages'} and p['phase'] in ('stage','verify'); day=p['day']; stage=p['phase']=='stage'; plan=p['pages']; n=len(plan); assert 1<=n<=7 and datetime.fromisoformat(day).date().isoformat()==day
 f='journal-monday/assets/data/publication-manifest.json'; ds='assets/data/publication-manifest.json'; before=json.loads(subprocess.check_output(['git','show',rev+':'+f])); after=json.loads(Path(f).read_text()); assert Path(ds).read_bytes()==subprocess.check_output(['git','show',rev+':'+ds]); assert before['date']<=day and after['date']==day and (stage or before['date']==day)
 protected=set(before)-{'items','date','updated_at','last_content_modified_at','targets','indexed_totals','daily_reader_coverage'}; assert set(before)==set(after) and all(before[k]==after[k] for k in protected)
 allowed={'음모론 검증소','역사·기록','연예계 뒷모습','재벌 가계도·지배구조','정치권 막후','혼맥·결혼비용','심층 기획'}
 keys={z['url'] for z in plan.values()}; assert len(keys)==n and [a for a in before['items'] if a['url'] not in keys]==[a for a in after['items'] if a['url'] not in keys] and len(after['items'])==len(before['items'])+(n if stage else 0)
 old={x['url']:x for x in before['items'] if x['url'] in keys}; new={x['url']:x for x in after['items'] if x['url'] in keys}; assert set(new)==keys and (not old if stage else set(old)==keys)
 from hashlib import sha256
 times=[]
 for filename,a in plan.items():
  assert filename.startswith(day+'-') and filename.endswith('.html') and '/' not in filename and a['url']=='https://insight2u.github.io/macro-research-hub/journal-monday/'+filename and a['section'] in allowed
  c=Path('journal-monday')/filename; h=BeautifulSoup(c.read_bytes(),'html.parser'); assert sha256(c.read_bytes()).hexdigest()==a['sha'] and h.select_one('link[rel=canonical]')['href']==a['url'] and h.select_one('main .sns-copy')
  r=new[a['url']]; assert r['id']==filename.removesuffix('.html') and r['date']==day and r['section']==a['section'] and (r['channel'],r['language'],r['edition'])==('web','ko','daily'); assert datetime.fromisoformat(r['modified_at']).tzinfo is not None
  if stage:assert r['status']=='published' and not {'published_at','verified_at','evidence_url'}&set(r);times.append(r['modified_at'])
  else:
   t=datetime.fromisoformat(r['published_at']); assert t.tzinfo is not None and t.date().isoformat()==day and old[a['url']]['status']=='published'; assert dict(old[a['url']],status='published_verified',published_at=r['published_at'],verified_at=r['published_at'],evidence_url=a['url'])==r;times.append(r['published_at'])
 k=n if stage else 0
 for key in ('targets','indexed_totals'):
  num=('article_topics','article_topics_published','article_pages_published') if key=='targets' else ('article_topics','article_pages'); assert after[key]=={a:v+k if a in num else v for a,v in before[key].items()}
 oldc=before['daily_reader_coverage']; expected=(dict(oldc,regular=oldc['regular']+k) if oldc['date']==day else dict(date=day,regular=k,extra=0,briefing=0,after_cutoff_extra=0)); assert after['daily_reader_coverage']==expected
 assert after['last_content_modified_at']==(max(times) if stage else before['last_content_modified_at']) and after['updated_at']==max(times)
 print('PASS Journal Monday regular batch',p['phase'],n,'exact articles; unrelated and DailyShot ledger rows preserved')
 sys.exit(0)
if 'dec26_caption_credit_links' in scope:
    # One-purpose validation for the three Dec 26 photo-swap commits. Other modes are unchanged.
    from hashlib import sha256
    from html import escape
    from urllib.parse import unquote
    import re

    mode = 'dec26_caption_credit_links'
    script = 'scripts/scoped-publication-ledger.py'
    swap_revs = (
        '37b922ccc96f169a95eeadd11e71e290f4cf6329',
        '93ec2ba56093e49be24e8623a125fa89ea978aaf',
        'ea44ad1364b6b6aee29f3026d3e5673e867ec094',
    )
    assert set(scope) == {'base', mode}
    q = scope[mode]
    assert set(q) == {'articles', 'validator_sha256'}
    digest = lambda b: sha256(b).hexdigest()
    assert digest(Path(script).read_bytes()) == q['validator_sha256']
    blob = lambda ref, path: subprocess.check_output(['git', 'show', f'{ref}:{path}'])
    allowed = {}
    for swap in swap_revs:
        subprocess.run(['git', 'merge-base', '--is-ancestor', swap, rev], check=True)
        names = subprocess.check_output(['git', 'diff-tree', '--no-commit-id', '--name-only', '-r', swap], text=True).splitlines()
        for p in names:
            assert p.endswith('.html') and p not in allowed and Path(p).name != 'index.html'
            allowed[p] = swap
    articles = q['articles']
    assert len(allowed) == 246 and set(articles) == set(allowed)
    changes = set(subprocess.check_output(['git','diff','--name-only',rev,'--'], text=True).splitlines())
    assert changes == set(allowed) | {script}, changes ^ (set(allowed) | {script})
    for p in ('index.html','journal-monday/index.html','magazines/index.html','innovation/index.html',
              'assets/data/publication-manifest.json','journal-monday/assets/data/publication-manifest.json',
              'assets/data/section-catalog.json'):
        assert Path(p).read_bytes() == blob(rev, p), p

    figure = re.compile(r'<figure\b[^>]*>.*?</figure\s*>', re.I | re.S)
    caption = re.compile(r'(<figcaption\b[^>]*>)(.*?)(</figcaption\s*>)', re.I | re.S)
    old_head = re.compile(r'<head\b[^>]*>.*?</head\s*>', re.I | re.S)
    license_name = re.compile(r'CC (BY(?:-SA)?) ([234]\.\d)( ca)?')
    cc_home = 'https://creativecommons.org/'
    commons_home = 'https://commons.wikimedia.org/wiki/File:'

    def media_name(src):
        u = urlsplit(src)
        assert u.scheme == 'https' and u.netloc in {'thumb.wikimedia.org','upload.wikimedia.org'}
        return unquote(u.path.split('/')[-2 if '/thumb/' in u.path else -1]).replace('_', ' ')

    def file_name(url):
        u = urlsplit(url)
        assert url.startswith(commons_home) and u.netloc == 'commons.wikimedia.org' and not u.query
        return unquote(u.path.removeprefix('/wiki/File:')).replace('_', ' ')

    def photo(raw):
        s = BeautifulSoup(raw, 'html.parser')
        image = s.select_one('img[src]')
        cap = s.select_one('figcaption')
        return (image['src'], cap) if image and cap else (None, None)

    def image_pairs(data):
        pairs = set()
        for block in figure.finditer(data):
            src, cap = photo(block[0])
            if src:
                pairs.add((src, cap.get_text(' ', strip=True)))
        return pairs

    def captions_from_swap(path):
        swap = allowed[path]
        older = image_pairs(blob(swap+'^', path).decode('utf-8'))
        selected = {}
        for block in figure.finditer(blob(swap, path).decode('utf-8')):
            src, cap = photo(block[0])
            if src and (src, cap.get_text(' ', strip=True)) not in older:
                u = urlsplit(src)
                if u.netloc in {'thumb.wikimedia.org','upload.wikimedia.org'} and '/commons/' in u.path:
                    m = caption.search(block[0])
                    assert m and src not in selected
                    selected[src] = m[2]
        return selected

    def wrap_text(body, label, url):
        # Wrap exactly one already-visible unlinked label, preserving text and every existing tag.
        bits = re.split(r'(<[^>]+>)', body)
        n, in_anchor = 0, False
        label_re = re.compile(r'(?<![\w-])' + re.escape(label) + r'(?![\w-])')
        for i, text in enumerate(bits):
            if i % 2:
                if re.match(r'<a(?:\s|>)', text, re.I):
                    assert not in_anchor
                    in_anchor = True
                elif re.match(r'</a\s*>', text, re.I):
                    assert in_anchor
                    in_anchor = False
            elif not in_anchor:
                bits[i], hits = label_re.subn(lambda hit: '<a href="'+escape(url, quote=True)+'">'+hit[0]+'</a>', text)
                n += hits
        assert n == 1 and not in_anchor, (label, n)
        return ''.join(bits)

    figures = source_links = pd_notices = 0
    for path, record in articles.items():
        assert set(record) == {'before_sha256','after_sha256','figures'}
        before, after = blob(rev,path), Path(path).read_bytes()
        assert digest(before) == record['before_sha256'] and digest(after) == record['after_sha256'] and before != after, path
        pristine, current = before.decode('utf-8'), after.decode('utf-8')
        assert old_head.findall(pristine) == old_head.findall(current), path
        expected = captions_from_swap(path)
        specs = record['figures']
        by_src = {v['src']: v for v in specs}
        assert len(by_src) == len(specs) and set(by_src) == set(expected), path
        seen = set()

        def amend(block):
            src, cap = photo(block[0])
            if src not in by_src:
                return block[0]
            assert src not in seen, (path, src)
            seen.add(src)
            spec = by_src[src]
            assert set(spec) == {'src','license','rights_url','file_url','add_file_url'}
            m = caption.search(block[0])
            assert m and m[2] == expected[src] and len(caption.findall(block[0])) == 1, path
            label, rights, file, add = (spec[x] for x in ('license','rights_url','file_url','add_file_url'))
            assert isinstance(add, bool) and not urlsplit(file).fragment
            assert media_name(src) == file_name(file), (path, src, file)
            file_links = [a['href'] for a in cap.select('a[href]') if a['href'].startswith(commons_home)]
            if add:
                assert not file_links
            else:
                assert len(file_links) == 1 and file_name(file_links[0]) == file_name(file), path
            assert not any(a['href'].startswith(cc_home) for a in cap.select('a[href]')), path
            if label == 'Public domain':
                assert rights in {file, file+'#Licensing'}, path
            elif label == 'CC0':
                assert rights == cc_home+'publicdomain/zero/1.0/', path
            else:
                lic = license_name.fullmatch(label)
                assert lic and rights == cc_home+'licenses/'+lic[1].lower()+'/'+lic[2]+'/'+('ca/' if lic[3] else ''), path
            body = wrap_text(m[2], label, rights)
            if add:
                body = wrap_text(body, '위키미디어 공용', file)
            return block[0][:m.start(2)]+body+block[0][m.end(2):]

        assert figure.sub(amend, pristine) == current, ('bytes outside permitted caption links changed', path)
        assert seen == set(expected), (path, seen)
        figures += len(specs)
        source_links += sum(v['add_file_url'] for v in specs)
        pd_notices += sum(v['license'] == 'Public domain' for v in specs)
    assert (figures,source_links,pd_notices) == (247,52,32), (figures,source_links,pd_notices)
    # The checked executor uses this only for the caption scope. Apply the normal title
    # gate's token, extension set, 24-character context, hash and per-path multiplicity.
    # The only extra allowance is an identical context already present on the fetched
    # origin/main, in the same path and with no increase in its occurrence count.
    from collections import Counter
    assert subprocess.check_output(['git','rev-parse','refs/remotes/origin/main'], text=True).strip() == rev, 'refresh origin/main and rebuild caption scope against its exact tip'
    token = '\uc758\uc7a5'
    extensions = {'.html','.js','.json','.md','.txt','.xml','.svg','.csv'}
    reviewed = json.loads(blob(rev,'scripts/publication-title-baseline.json'))
    names = subprocess.check_output(['git','ls-files','-z']).decode('utf-8').rstrip('\0').split('\0')
    baseline_names = set(subprocess.check_output(['git','ls-tree','-rz','--name-only',rev]).decode('utf-8').rstrip('\0').split('\0'))

    def title_contexts(text):
        return Counter(text[max(0,hit.start()-24):hit.end()+24] for hit in re.finditer(token,text))

    bad, total, live_only = [], 0, 0
    for name in names:
        path = Path(name)
        if path.suffix not in extensions or name.startswith('scripts/') or not path.is_file():
            continue
        try:
            current_text = path.read_bytes().decode('utf-8')
        except UnicodeError:
            continue
        contexts = title_contexts(current_text)
        if not contexts:
            continue
        total += sum(contexts.values())
        live = title_contexts(blob(rev,name).decode('utf-8')) if name in baseline_names else Counter()
        allowed_hashes = Counter(reviewed.get(name, []))
        for context, amount in contexts.items():
            key = digest(context.encode('utf-8'))
            live_only += max(0, min(amount, live[context])-allowed_hashes[key])
        extra = contexts - live
        # Count any existing exact-context occurrences against the reviewed slots first.
        allowed_hashes -= Counter({digest(context.encode('utf-8')):amount for context,amount in (contexts & live).items()})
        for context, amount in extra.items():
            key = digest(context.encode('utf-8'))
            if amount > allowed_hashes[key]:
                bad.append(name)
            allowed_hashes[key] = max(0,allowed_hashes[key]-amount)
    assert not bad, 'STOP caption compare title gate: unreviewed changed or new title-token context in '+', '.join(sorted(set(bad)))
    print(f'PASS caption compare title gate: {total} title-token contexts, including {live_only} byte-identical origin/main contexts outside the recorded baseline; no new unreviewed contexts')

    print(f'PASS Dec 26 preserve-compare: {len(articles)} article files, {figures} caption-only rights links ({pd_notices} file-specific public-domain notices), {source_links} Commons-file links; all other article bytes, heads, home, gateways, catalog, and both ledgers preserved')
    sys.exit(0)

if 'dec25_article_correction_no_ledger' in scope:
 from hashlib import sha256
 import re
 mode='dec25_article_correction_no_ledger'
 assert set(scope)=={'base',mode}
 q=scope[mode]; assert set(q)=={'articles','index'}
 ds='assets/data/publication-manifest.json'; jm='journal-monday/assets/data/publication-manifest.json'
 original=lambda p:subprocess.check_output(['git','show',rev+':'+p])
 arts=q['articles']; assert isinstance(arts,dict) and 1<=len(arts)<=12
 expected=set(arts)|({'index.html'} if q.get('index') else set())
 diff=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())
 assert diff-{'scripts/scoped-publication-ledger.py'}==expected and diff<=expected|{'scripts/scoped-publication-ledger.py'},(diff,expected)
 assert Path(ds).read_bytes()==original(ds) and Path(jm).read_bytes()==original(jm)
 publisher='https://insight2u.github.io/macro-research-hub/'
 for path,a in arts.items():
  assert set(a)=={'before_sha256','corrected_sha256','h1_before','h1_after'}
  raw=Path(path).read_bytes(); before=original(path)
  assert sha256(before).hexdigest()==a['before_sha256'] and sha256(raw).hexdigest()==a['corrected_sha256'] and before!=raw
  pre=BeautifulSoup(before,'html.parser'); post=BeautifulSoup(raw,'html.parser')
  url=publisher+path
  assert pre.select_one('link[rel="canonical"]')['href']==url==post.select_one('link[rel="canonical"]')['href']
  assert pre.h1.get_text(strip=True)==a['h1_before'] and post.h1.get_text(strip=True)==a['h1_after']
  assert not post.select_one('meta[name="dailyshot-preview"], meta[name="dailyshot-preview-only"]')
  assert not any('noindex' in (r.get('content') or '').lower() for r in post.select('meta[name="robots"]'))
  assert '비공개 편집 시안' not in post.get_text()
  import html as _h
  src=raw.decode('utf-8'); md={}
  for m in re.findall(r'<meta[^>]*>',src):
   k=re.search(r'(?:name|property)="([^"]*)"',m); c=re.search(r'content="([^"]*)"',m)
   if k and c: md[k.group(1)]=_h.unescape(c.group(1))
  title=_h.unescape(post.title.get_text())
  assert md.get('og:title') and re.split(r'\s+\|\s+',md['og:title'])[0].strip()==re.split(r'\s+\|\s+',title)[0].strip()
  assert md.get('og:description')==md.get('description') and md.get('description')
 idx=q.get('index')
 if idx:
  assert set(idx)=={'cards','count_before','count_after','russia_card'}
  before=original('index.html').decode(); cur=Path('index.html').read_text()
  def split(html):
   start='<section aria-label="매거진 기사 전광판" id="macro-article-board">'
   i=html.index(start); j=html.index('<a class="mab-item" href="2026-12-24-',i)
   return html[:i]+'@@BOARD@@'+html[j:]
  assert split(before)==split(cur),'change outside the article board block'
  blk=cur[cur.index('<section aria-label="매거진 기사 전광판" id="macro-article-board">'):cur.index('<a class="mab-item" href="2026-12-24-')]
  cards=re.findall(r'<a class="mab-item" href="([^"]+)"',blk)
  assert len(cards)==idx['cards'] and len(set(cards))==len(cards)
  assert idx['russia_card'] in cards and cards[0]==idx['russia_card']
  for href in idx['count_before']:
   assert href in cards,href
  assert ('오늘 %d편'%idx['count_after']) in cur and ('오늘 %d편'%len(idx['count_before'])) not in cur
 print('PASS: %d article corrections with unchanged publication ledgers, index board %s'%(len(arts),('%d cards'%len(cards)) if idx else 'untouched'))
 sys.exit(0)
if 'dec25_verified_correction' in scope or 'dec25_xjapan_verified_correction' in scope:
    from hashlib import sha256
    from datetime import timedelta
    mode='dec25_xjapan_verified_correction' if 'dec25_xjapan_verified_correction' in scope else 'dec25_verified_correction'
    assert set(scope)=={'base',mode}
    q=scope[mode]
    assert set(q)=={'modified_at','articles'}
    day='2026-12-25'
    publisher='https://insight2u.github.io/macro-research-hub/'
    ds='assets/data/publication-manifest.json'
    jm='journal-monday/assets/data/publication-manifest.json'
    catalog='assets/data/section-catalog.json'
    expected={
        '2026-12-25-chaebol-tmap-goldman-6000-ko.html':(ds,'재벌집의 도박판'),
        '2026-12-25-opinion-public-institutions-relocation-174-ko.html':(ds,'네 생각·내 생각·우리 생각'),
        '2026-12-25-factory-sme-ai-adoption-1-percent-ko.html':(ds,'공장장 보고'),
        'journal-monday/2026-12-25-sk-chey-family-governance-9440.html':(jm,'재벌 가계도·지배구조'),
    }
    if mode=='dec25_xjapan_verified_correction':
        expected={'2026-12-25-life-x-japan-visual-kei-hide-yoshiki-ko.html':(ds,'라이프人정글')}
        modified_paths=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())
        assert modified_paths==set(expected)|{ds,catalog,'index.html','scripts/scoped-publication-ledger.py'},modified_paths
    assert set(q['articles'])==set(expected)
    def stamp(value):
        t=datetime.fromisoformat(value)
        assert t.utcoffset()==timedelta(hours=9) and t.date().isoformat()==day
        return t
    modified=stamp(q['modified_at'])
    original=lambda p:subprocess.check_output(['git','show',rev+':'+p])
    additions={ds:[],jm:[]}; titles={}
    for path,(ledger,section) in expected.items():
        a=q['articles'][path]
        assert set(a)=={'before_sha256','corrected_sha256','first_reader_at'}
        t=stamp(a['first_reader_at'])
        first_floor='T07:22:39' if mode=='dec25_xjapan_verified_correction' else 'T07:01:15'
        assert datetime.fromisoformat(day+first_floor+'+09:00')<=t<=modified
        raw=Path(path).read_bytes(); before=original(path)
        assert sha256(before).hexdigest()==a['before_sha256'] and sha256(raw).hexdigest()==a['corrected_sha256'] and before!=raw
        url=publisher+path
        pre=BeautifulSoup(before,'html.parser'); post=BeautifulSoup(raw,'html.parser')
        assert pre.select_one('link[rel="canonical"]')['href']==url==post.select_one('link[rel="canonical"]')['href']
        assert post.h1 and post.select_one('meta[property="og:title"]')['content']==post.h1.get_text(strip=True)
        titles[Path(path).name]=post.h1.get_text(strip=True)
        additions[ledger].append(dict(id=Path(path).stem,date=day,url=url,section=section,channel='web',language='ko',status='published_verified',modified_at=q['modified_at'],edition='daily',published_at=a['first_reader_at'],verified_at=a['first_reader_at'],evidence_url=url))
    for f,rows in additions.items():
        if not rows:
            assert Path(f).read_bytes()==original(f)
            continue
        old=json.loads(original(f)); new=json.loads(Path(f).read_bytes())
        keys={x['url'] for x in rows}; assert not keys&{r['url'] for r in old['items']}
        assert [r for r in new['items'] if r['url'] not in keys]==old['items']
        assert sorted((r for r in new['items'] if r['url'] in keys),key=lambda r:r['url'])==sorted(rows,key=lambda r:r['url'])
        base_totals=old['indexed_totals']
        assert new['indexed_totals']=={k:v+len(rows) if k in {'article_topics','article_pages'} else v for k,v in base_totals.items()}
        assert set(new)==set(old)
        assert all(new[k]==v for k,v in old.items() if k not in {'items','indexed_totals','updated_at','last_content_modified_at'})
        for k in ('updated_at','last_content_modified_at'):
            if k in old:
                assert new[k]==(q['modified_at'] if datetime.fromisoformat(old[k])<modified else old[k])
    old=json.loads(original(catalog)); new=json.loads(Path(catalog).read_bytes())
    root_articles={Path(path).name for path,(ledger,_) in expected.items() if ledger==ds}
    assert set(new)==set(old) and all(new[k]==v for k,v in old.items() if k!='rows')
    assert not root_articles&{r.get('filename') for r in old['rows']}
    assert [r for r in new['rows'] if r.get('filename') not in root_articles]==old['rows']
    c=[r for r in new['rows'] if r.get('filename') in root_articles]
    assert len(c)==len(root_articles) and {r['filename'] for r in c}==root_articles
    for r in c:
        f=r['filename']; assert r['title']==titles[f] and r['date'].replace('.','-')==day
        assert (r.get('publication_urls') or r.get('urls') or {}).get('ko') in {f,'./'+f,publisher+f}
    if mode=='dec25_xjapan_verified_correction':
        f=next(iter(expected)); old_home=original('index.html').decode(); new_home=Path('index.html').read_text()
        home=BeautifulSoup(new_home,'html.parser'); card=home.find('a',class_='mab-item',href=f)
        assert card and card.em and titles[f] in [str(v).strip() for v in card.find_all(string=True,recursive=False)]
        details=BeautifulSoup(Path(f).read_bytes(),'html.parser').select_one('meta[name=description]')['content']
        assert card.em.get_text(strip=True)==details
        import re
        rule=r'<a\b[^>]*href="'+re.escape(f)+r'"[^>]*>[^<]*(?:<small>[^<]*</small>)[^<]*<em>[^<]*</em></a>'
        o,no=re.subn(rule,'<reviewed-card>',old_home); n,nn=re.subn(rule,'<reviewed-card>',new_home)
        assert no==nn==1 and o==n
    print(f'PASS Dec 25 scoped correction: {len(expected)} articles, {len(root_articles)} catalog rows; unrelated rows and prior issue counts preserved')
    sys.exit(0)
if 'dec25_xjapan_supplement' in scope:
    from hashlib import sha256
    from datetime import timedelta
    assert set(scope)=={'base','dec25_xjapan_supplement'}
    q=scope['dec25_xjapan_supplement']; assert set(q)=={'modified_at','articles'}
    modified=datetime.fromisoformat(q['modified_at']); assert modified.utcoffset()==timedelta(hours=9) and modified.date().isoformat()=='2026-12-25'
    ds='assets/data/publication-manifest.json'; jm='journal-monday/assets/data/publication-manifest.json'; catalog='assets/data/section-catalog.json'
    article='2026-12-25-life-x-japan-visual-kei-hide-yoshiki-ko.html'
    assert set(q['articles'])=={article}
    a=q['articles'][article]; assert set(a)=={'before_sha256','corrected_sha256','first_reader_at'}
    first=datetime.fromisoformat(a['first_reader_at']); assert first.utcoffset()==timedelta(hours=9) and first<=modified
    paths={article,'scripts/scoped-publication-ledger.py'}
    modified_paths=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())
    assert modified_paths==paths,modified_paths
    original=lambda p:subprocess.check_output(['git','show',rev+':'+p])
    # Length supplement scope: the one live article only; both publication ledgers, the catalog and the home stay byte-identical.
    for f in (ds,jm,catalog,'index.html'): assert Path(f).read_bytes()==original(f),f
    raw=Path(article).read_bytes(); before=original(article)
    assert sha256(before).hexdigest()==a['before_sha256'] and sha256(raw).hexdigest()==a['corrected_sha256'] and before!=raw
    url='https://insight2u.github.io/macro-research-hub/'+article
    pre=BeautifulSoup(before,'html.parser'); post=BeautifulSoup(raw,'html.parser')
    assert pre.select_one('link[rel="canonical"]')['href']==url==post.select_one('link[rel="canonical"]')['href']
    assert post.h1.get_text(strip=True)==pre.h1.get_text(strip=True)
    assert post.select_one('meta[property="og:title"]')['content']==post.h1.get_text(strip=True)
    assert pre.select_one('meta[name=description]')['content']==post.select_one('meta[name=description]')['content']
    assert pre.select_one('meta[property="og:description"]')['content']==post.select_one('meta[property="og:description"]')['content']
    # The supplement only adds prose: one paragraph and one source entry, every other block unchanged and in order.
    pre_blocks=[str(x) for x in pre.select('main > *')]; post_blocks=[str(x) for x in post.select('main > *')]
    assert len(post_blocks)==len(pre_blocks)+1,(len(pre_blocks),len(post_blocks))
    new_p=[b for b in post_blocks if b.startswith('<p>밴드 공식 소개에 따르면 엑스재팬은 2010년')]
    assert len(new_p)==1
    rest=[b for b in post_blocks if b!=new_p[0]]
    assert rest[:-1]==pre_blocks[:-1]
    assert rest[-1]==pre_blocks[-1].replace('</ul>','<li><a href="https://www.sundance.org/blogs/sundance-institute-announces-feature-film-awards-for-2016-sundance-film-festival-3/">선댄스영화제: 2016년 수상 발표(월드 시네마 다큐멘터리 부문 심사위원 특별상·편집)</a></li></ul>')
    text=post.get_text(' ',strip=True)
    for bad in ('14만 석','14만석','13만 석','편집상을 받았다','세 질문'):
        assert bad not in text,bad
    for need in ('롤라팔루자','닛산 스타디움','매디슨 스퀘어 가든','두 편집자','월드 시네마 다큐멘터리 부문 심사위원 특별상(편집)','선댄스영화제: 2016년 수상 발표'):
        assert need in text,need
    print('PASS Dec 25 X Japan length supplement: single live article, one inserted paragraph plus one source entry; headline, share metadata, both ledgers, catalog and home byte-identical to base')
    sys.exit(0)

if 'dec25_gatchaman_correction' in scope:
    from hashlib import sha256
    from datetime import timedelta
    import re
    assert set(scope)=={'base','dec25_gatchaman_correction'}
    q=scope['dec25_gatchaman_correction']; assert set(q)=={'modified_at','articles'}
    modified=datetime.fromisoformat(q['modified_at']); assert modified.utcoffset()==timedelta(hours=9) and modified.date().isoformat()=='2026-12-25'
    ds='assets/data/publication-manifest.json'; jm='journal-monday/assets/data/publication-manifest.json'; catalog='assets/data/section-catalog.json'
    article='2026-12-24-superrobot-gatchaman-eagle-five-ending-ko.html'
    assert set(q['articles'])=={article}
    a=q['articles'][article]; assert set(a)=={'before_sha256','corrected_sha256','first_reader_at'}
    first=datetime.fromisoformat(a['first_reader_at']); assert first.utcoffset()==timedelta(hours=9) and first<=modified
    paths={article,'index.html','scripts/scoped-publication-ledger.py'}
    modified_paths=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())
    assert modified_paths==paths,modified_paths
    original=lambda p:subprocess.check_output(['git','show',rev+':'+p])
    # Owner-approved scope: existing article and its existing home card only. Both publication ledgers stay byte-identical.
    for f in (ds,jm,catalog): assert Path(f).read_bytes()==original(f),f
    raw=Path(article).read_bytes(); before=original(article)
    assert sha256(before).hexdigest()==a['before_sha256'] and sha256(raw).hexdigest()==a['corrected_sha256'] and before!=raw
    url='https://insight2u.github.io/macro-research-hub/'+article
    pre=BeautifulSoup(before,'html.parser'); post=BeautifulSoup(raw,'html.parser')
    assert pre.select_one('link[rel="canonical"]')['href']==url==post.select_one('link[rel="canonical"]')['href']
    title=post.h1.get_text(strip=True)
    assert post.select_one('meta[property="og:title"]')['content']==title
    assert re.split(r'\s+\|\s+',post.title.get_text())[0].strip()==title
    desc=post.select_one('meta[name=description]')['content']
    assert desc==post.select_one('meta[property="og:description"]')['content']
    assert desc!=pre.select_one('meta[name=description]')['content']
    text=post.get_text(' ',strip=True)
    for stale in ('전원 사망으로 추정','2인자는 한 번 죽었','콘돌 죠의 죽음','편집과 더빙의 차이','결말이 전원 사망인지'):
        assert stale not in text,stale
    assert text.count('국내 방송별 편집판')==2
    old_home=original('index.html').decode(); new_home=Path('index.html').read_text()
    card=BeautifulSoup(new_home,'html.parser').find('a',class_='mab-item',href=article)
    assert card and card.em and card.em.get_text(strip=True)==desc
    assert title in [str(v).strip() for v in card.find_all(string=True,recursive=False)]
    rule=r'<a\b[^>]*href="'+re.escape(article)+r'"[^>]*>[^<]*(?:<small>[^<]*</small>)[^<]*<em>[^<]*</em></a>'
    o,no=re.subn(rule,'<reviewed-card>',old_home); n,nn=re.subn(rule,'<reviewed-card>',new_home)
    assert no==nn==1 and o==n
    print('PASS Dec 25 Gatchaman correction: existing article and home card only, approved title/description parity, both publication ledgers and catalog byte-identical to base')
    sys.exit(0)
if 'dec25_jm_nbs_chart_correction' in scope:
    from hashlib import sha256
    from datetime import timedelta
    assert set(scope)=={'base','dec25_jm_nbs_chart_correction'}
    q=scope['dec25_jm_nbs_chart_correction']; assert set(q)=={'modified_at','articles'}
    modified=datetime.fromisoformat(q['modified_at']); assert modified.utcoffset()==timedelta(hours=9) and modified.date().isoformat()=='2026-12-25'
    ds='assets/data/publication-manifest.json'; jm='journal-monday/assets/data/publication-manifest.json'; catalog='assets/data/section-catalog.json'
    article='journal-monday/2026-12-25-politics-nbs-36-56-undecided-34.html'
    assert set(q['articles'])=={article}
    a=q['articles'][article]; assert set(a)=={'before_sha256','corrected_sha256','first_reader_at'}
    first=datetime.fromisoformat(a['first_reader_at']); assert first.utcoffset()==timedelta(hours=9) and first<=modified
    paths={article,'scripts/scoped-publication-ledger.py'}
    modified_paths=set(subprocess.check_output(['git','diff','--name-only',rev,'--'],text=True).splitlines())
    assert modified_paths==paths,modified_paths
    original=lambda p:subprocess.check_output(['git','show',rev+':'+p])
    # QA chart correction scope: the one live article only; both publication ledgers and the catalog stay byte-identical.
    for f in (ds,jm,catalog): assert Path(f).read_bytes()==original(f),f
    raw=Path(article).read_bytes(); before=original(article)
    assert sha256(before).hexdigest()==a['before_sha256'] and sha256(raw).hexdigest()==a['corrected_sha256'] and before!=raw
    url='https://insight2u.github.io/macro-research-hub/'+article
    pre=BeautifulSoup(before,'html.parser'); post=BeautifulSoup(raw,'html.parser')
    assert pre.select_one('link[rel="canonical"]')['href']==url==post.select_one('link[rel="canonical"]')['href']
    for doc in (pre,post):
        assert doc.h1.get_text(strip=True)=='긍정 36%, 부정 56%, 그리고 유보 34% — 지지율이 빠진 자리에서 여야가 보는 서로 다른 지도'
        assert doc.select_one('meta[property="og:title"]')['content']==doc.h1.get_text(strip=True)
    assert pre.select_one('meta[name=description]')['content']==post.select_one('meta[name=description]')['content']
    assert pre.select_one('meta[property="og:description"]')['content']==post.select_one('meta[property="og:description"]')['content']
    svgs=post.select('svg'); assert len(svgs)==1 and str(pre.select('svg')[0])!=str(svgs[0])
    chart=svgs[0].get_text(' ',strip=True)
    for token in ('문항 1','문항 2','대통령 국정운영 평가','정당 지지도','36%','56%','30%','28%','34%','등록번호 17424','응답 이동을 뜻하지 않습니다'):
        assert token in chart,token
    assert '지지 정당 없음·모름·무응답' in chart
    cap=post.select_one('figure figcaption').get_text(' ',strip=True)
    for token in ('서로 다른 두 질문','등록번호 17424','응답률 15.7%','응답 이동을 뜻하지 않는다'):
        assert token in cap,token
    text=post.get_text(' ',strip=True)
    for bad in ('빠진 지지율은 상대 진영으로','유보로 빠졌다는 뜻으로','정당 지지도 1위는 유보층','빈 의자가 34%다','둘 다 제자리 근처'):
        assert bad not in text,bad
    lead=post.select_one('.why-important').get_text(' ',strip=True)
    for required in ('더불어민주당은 30%로 직전 조사 대비 5%포인트 하락','국민의힘은 28%로 2%포인트 상승','국정운영 평가와 정당 지지도는 같은 조사에 담긴 서로 다른 질문'):
        assert required in lead,required
    sns=post.select_one('.sns-copy').get_text(' ',strip=True)
    assert '국정운영 긍정 36%·부정 56%, 정당 지지도는 민주 30%·국힘 28%·유보 34%. NBS가 따로 물은 두 질문이다.' in sns
    assert '응답률 15.7%' in text
    print('PASS Dec 25 Journal Monday NBS chart correction: single live article, two separated questions with registration number, headline and share metadata unchanged, both publication ledgers and catalog byte-identical to base')
    sys.exit(0)
if not 1<=len(scope['manifests'])<=2 or set(scope['manifests'])-base_paths:raise SystemExit('invalid ledger scope')
for f,plan in scope['manifests'].items():
 before=json.loads(subprocess.check_output(['git','show',rev+':'+f])); after=json.loads(Path(f).read_text()); url=plan['url']; a=[x for x in before['items'] if x['url']==url];b=[x for x in after['items'] if x['url']==url];
 assert len(a)<=1 and len(b)==1 and [x for x in before['items'] if x['url']!=url]==[x for x in after['items'] if x['url']!=url],f
 row=b[0]; assert row['date']==before['date'] and row['edition']=='extra' and row['channel']=='web' and row['language']=='ko' and row['section']==plan['section']; assert sorted(set(before)^set(after)) in ([],['release_state'])
 keypath='journal-monday/' if f.startswith('journal-monday/') else ''; page=Path(keypath+urlsplit(url).path.rsplit('/',1)[1]);assert page.is_file(); assert BeautifulSoup(page.read_text(),'html.parser').select_one('link[rel=canonical]')['href']==url
 allow={'items','indexed_totals','updated_at','last_content_modified_at','release_state','daily_reader_coverage','targets'}
 assert all(before.get(k)==after.get(k) for k in (set(before)|set(after))-allow),f
 coverage1=before.get('daily_reader_coverage'); coverage2=after.get('daily_reader_coverage')
 if coverage1 is not None:
  assert coverage2==dict(coverage1,after_cutoff_extra=coverage1.get('after_cutoff_extra',0)+(not a)),f
 else:assert coverage2 is None
 if plan['counts']=='preserve':assert before['targets']==after['targets']
 else:
  assert plan['counts']=='increment' and all(after['targets'].get(k)==v+(not a) if k in ('article_topics','article_topics_published','article_pages_published') else after['targets'].get(k)==v for k,v in before['targets'].items()),f
 assert after['indexed_totals']==dict(before['indexed_totals'],article_topics=before['indexed_totals']['article_topics']+(not a),article_pages=before['indexed_totals']['article_pages']+(not a)),f
 if not a:
  assert row['status']=='publish_in_progress' and 'published_at' not in row and 'verified_at' not in row
 else:
  ts=datetime.fromisoformat(row['published_at']); assert a[0]['status']=='publish_in_progress' and row['status'] in ('published','published_verified') and row['published_at']==row['verified_at'] and row['evidence_url']==url and ts.tzinfo is not None
  assert all(row.get(k)==v for k,v in a[0].items() if k!='status')
 print('PASS: scoped publication ledger',f,'prior',len(before['items']),'current',len(after['items']),'unrelated rows/coverage preserved',row['status'])
