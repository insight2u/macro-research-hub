#!/usr/bin/env python3
"""Validate only a dedicated DailyShot text briefing. The article gate is unchanged."""
import re, sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

class Brief(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]; self.meta={};self.ids=set();self.links=[];self.sources=[];self.canonical=[];self.insources=False;self.body=False;self.text=[];self.h1=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs);self.tags.append(tag)
        if tag=='main':self.body=True
        if tag=='meta':self.meta[a.get('name',a.get('property',''))]=a.get('content','')
        if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href',''))
        if tag=='ol' and a.get('class')=='brief-sources':self.insources=True
        if self.insources and a.get('id'):self.ids.add(a['id'])
        if self.body and tag=='h1':self.h1+=1
        if tag=='a' and self.body:
            (self.sources if self.insources else self.links).append(a.get('href',''))
    def handle_endtag(self, tag):
        if tag=='ol':self.insources=False
        if tag=='main':self.body=False
    def handle_data(self,data):
        if self.body and not self.insources:self.text.append(data)

def check(path):
    match=re.fullmatch(r'briefing/(\d{4}-\d{2}-\d{2})\.html',path)
    if not match: raise ValueError('only briefing/YYYY-MM-DD.html can use this check')
    d=match.group(1); year, month, day = map(int,d.split('-')); date(year,month,day)
    b=Brief();b.feed(Path(path).read_text())
    official={'bls.gov','federalreserve.gov','kdi.re.kr','mof.go.jp','boj.or.jp'}
    hosts={(urlparse(u).hostname or '').removeprefix('www.') for u in b.sources if urlparse(u).scheme=='https'}
    text=' '.join(b.text);n=len(re.sub(r'\s+','',text))
    base='https://insight2u.github.io/macro-research-hub/'
    tests=[(b.meta.get('dailyshot:format')=='morning-briefing' and b.meta.get('og:type')!='article','briefing format'),(b.meta.get('article:published_time')==d+'T07:00:00+09:00' and f'{month}월 {day}일 아침 브리핑' in text,'matching issue date'),(b.canonical==[base+path] and b.meta.get('og:url')==base+path,'canonical'),(not(set(b.tags)&{'figure','table','img','video','audio','iframe','embed','object','svg','canvas','script'}) and not any('image' in k for k in b.meta),'text only'),(b.h1==1 and '오늘의 3줄 요약' in text and 200<=n<=1600,'readable short briefing'),(len(hosts)>=3 and len(hosts-official)>=2 and all(urlparse(u).scheme=='https' for u in b.sources),'independent sources'),(all(u.startswith('#src-') and u[1:] in b.ids for u in b.links) and len(set(b.links))>=3,'inline source anchors')]
    failures=[msg for valid,msg in tests if not valid]
    if failures:raise ValueError(', '.join(failures))
    print(f'PASS: {path}: {n} text characters, {len(hosts)} source domains; article gate unmodified.')
if __name__=='__main__':
    try:
        if len(sys.argv)!=2:raise ValueError('provide one briefing path')
        check(sys.argv[1]);
    except (OSError,ValueError) as e:sys.exit(f'FAIL: {e}')
