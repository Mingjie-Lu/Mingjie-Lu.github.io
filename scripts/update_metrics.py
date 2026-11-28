"""Refresh DOI-specific citation snapshots. Incomplete fetches never replace a complete snapshot."""
import json, os, pathlib, urllib.request, urllib.parse, datetime, time
root=pathlib.Path(__file__).resolve().parent.parent
papers=json.loads((root/'data/publications.json').read_text())
headers={'User-Agent':'MingjieLuAcademicSite/2.0 (https://mingjielu.com; mailto:lumj28@mail2.sysu.edu.cn)','Accept':'application/json'}
def get(url):
    req=urllib.request.Request(url,headers=headers)
    with urllib.request.urlopen(req,timeout=25) as response:return json.load(response)
def count(v):return type(v) is int and v>=0
for source in ('crossref','openalex'):
    values={}
    for paper in papers:
        doi=paper['doi']
        try:
            if source=='crossref':
                m=get('https://api.crossref.org/works/'+urllib.parse.quote(doi,safe=''))['message'];v=m.get('is-referenced-by-count');assert m['DOI'].lower()==doi.lower() and count(v);values[doi]={'count':v}
            else:
                params={'select':'doi,cited_by_count,counts_by_year'}
                if os.environ.get('OPENALEX_API_KEY'):params['api_key']=os.environ['OPENALEX_API_KEY']
                m=get('https://api.openalex.org/works/https://doi.org/'+doi+'?'+urllib.parse.urlencode(params));v=m.get('cited_by_count');assert m['doi'].lower()=='https://doi.org/'+doi.lower() and count(v);values[doi]={'count':v,'years':[x for x in (m.get('counts_by_year') or []) if type(x.get('year')) is int and count(x.get('cited_by_count'))]}
        except Exception as exc:
            print(f'{source}: {doi}: {type(exc).__name__} (not replacing a complete snapshot if incomplete)')
        time.sleep(1)
    if len(values)==len(papers):
        payload={'source':source,'fetchedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'papers':values}
        (root/'data'/f'metrics-{source}.json').write_text(json.dumps(payload,indent=2)+'\n')
        print(f'{source}: wrote {len(values)} records')
    else:print(f'{source}: snapshot unchanged ({len(values)}/{len(papers)} records)')
