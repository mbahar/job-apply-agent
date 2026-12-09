"""Sweep Greenhouse, Ashby and Lever boards in slugs.json for matching titles published since a date.
Usage: python3 sweep_ats.py --since 2026-12-06   -> ats_new.json   (pip install aiohttp)"""
import json, asyncio, aiohttp, datetime, argparse, os, sys
sys.path.insert(0, os.path.dirname(__file__)); from common import UA, TITLE_RE, EXCLUDE_RE
ap = argparse.ArgumentParser(); ap.add_argument('--since', required=True); ap.add_argument('--slugs', default='slugs.json'); a = ap.parse_args()
CUT = datetime.datetime.fromisoformat(a.since).replace(tzinfo=datetime.timezone.utc)
s = json.load(open(a.slugs)); out = []
def pdt(v):
    if v is None: return None
    if isinstance(v, (int, float)): return datetime.datetime.fromtimestamp(v / 1000, datetime.timezone.utc)
    try: return datetime.datetime.fromisoformat(v.replace('Z', '+00:00'))
    except Exception: return None
def keep(t): return TITLE_RE.search(t or '') and not EXCLUDE_RE.search(t or '')
async def get(sess, url):
    try:
        async with sess.get(url, headers=UA, timeout=aiohttp.ClientTimeout(total=40)) as r:
            return await r.json(content_type=None) if r.status == 200 else None
    except Exception: return None
async def gh(sess, o):
    d = await get(sess, f'https://boards-api.greenhouse.io/v1/boards/{o}/jobs') or {}
    for j in d.get('jobs', []):
        t = pdt(j.get('first_published'))
        if t and t >= CUT and keep(j['title']):
            out.append(dict(ats='gh', org=o, id=j['id'], title=j['title'], loc=(j.get('location') or {}).get('name'), pub=str(t), field='first_published', url=j.get('absolute_url')))
async def ash(sess, o):
    d = await get(sess, f'https://api.ashbyhq.com/posting-api/job-board/{o}?includeCompensation=true') or {}
    for j in d.get('jobs', []):
        t = pdt(j.get('publishedAt'))
        if t and t >= CUT and keep(j['title']):
            out.append(dict(ats='ash', org=o, id=j['id'], title=j['title'], loc=j.get('location'), remote=j.get('isRemote'), pub=str(t), field='publishedAt', url=j.get('jobUrl'), comp=(j.get('compensation') or {}).get('compensationTierSummary')))
async def lev(sess, o):
    d = await get(sess, f'https://api.lever.co/v0/postings/{o}?mode=json')
    for j in d if isinstance(d, list) else []:
        t = pdt(j.get('createdAt'))
        if t and t >= CUT and keep(j['text']):
            out.append(dict(ats='lev', org=o, id=j['id'], title=j['text'], loc=(j.get('categories') or {}).get('location'), pub=str(t), field='createdAt', url=j.get('hostedUrl'), comp=j.get('salaryRange')))
async def main():
    async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(limit=30), trust_env=True) as sess:
        await asyncio.gather(*[gh(sess, o) for o in s['gh']], *[ash(sess, o) for o in s['ash']], *[lev(sess, o) for o in s['lev']])
asyncio.run(main())
json.dump(out, open('ats_new.json', 'w'), indent=1)
for j in out: print(j['ats'], j['org'], '|', j['title'], '|', j['loc'], '|', j['pub'][:10], '|', j.get('comp'))
print(len(out), 'postings -> ats_new.json')
