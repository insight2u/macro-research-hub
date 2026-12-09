import json,sys,datetime
slug,section=sys.argv[1],sys.argv[2]
p='assets/data/publication-manifest.json'; m=json.load(open(p,encoding='utf-8'))
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%dT%H:%M:%S+09:00')
id_=slug+'-ko'
if not any(i['id']==id_ for i in m['items']):
    m['items'].append({"id":id_,"date":"2026-12-08","url":"https://insight2u.github.io/macro-research-hub/"+id_+".html","published_at":now,"channel":"web","language":"ko","status":"published","modified_at":now,"section":section})
    m['indexed_totals']['article_topics']+=1; m['indexed_totals']['article_pages']+=1
    t=m['targets']
    for k in ('article_topics_published','article_pages_published','article_topics_prepared','article_pages_prepared'): t[k]+=1
m['updated_at']=now; m['last_content_modified_at']=now
json.dump(m,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); print(len(m['items']))
