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
 assert after['indexed_totals']=={k:v+(n if k in totals else 0) for k,v in before['indexed_totals'].items()}
 assert after['targets']=={k:v+(n if k in counters else 0) for k,v in before['targets'].items()}
 coverage=before['daily_reader_coverage']; assert after['daily_reader_coverage']==dict(coverage,after_cutoff_extra=coverage['after_cutoff_extra']+n)
 assert datetime.fromisoformat(after['updated_at']).tzinfo is not None
 expected_content=max(new[u]['modified_at'] for u in plans) if stage else before['last_content_modified_at']; assert after['last_content_modified_at']==expected_content
 print(f'PASS: supplemental batch {phase}; {len(plans)} articles, prior {len(old)} current {len(new)}, unrelated rows and morning counts preserved')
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
