"""Sweep Getro-powered VC job boards. Usage: python3 getro_sweep.py --since-days 2 [--boards jobs.accel.com,...]  -> getro.json"""
import requests, re, json, time, argparse, os, sys, concurrent.futures as cf
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__)); from common import UA, QUERIES
DEFAULT = ("jobs.accel.com jobs.generalcatalyst.com jobs.khoslaventures.com jobs.insightpartners.com jobs.thrivecap.com "
           "jobs.menlovc.com jobs.craftventures.com jobs.signalfire.com jobs.svangel.com jobs.techstars.com jobs.luxcapital.com "
           "jobs.greycroft.com jobs.lererhippeau.com jobs.firstmark.com jobs.sapphireventures.com jobs.scalevp.com jobs.8vc.com "
           "jobs.nyca.com jobs.ggvc.com jobs.dcvc.com jobs.primary.vc jobs.trueventures.com jobs.headline.com jobs.summitpartners.com")
ap = argparse.ArgumentParser(); ap.add_argument('--since-days', type=float, default=2); ap.add_argument('--boards', default=''); a = ap.parse_args()
boards = (a.boards.replace(',', ' ') or DEFAULT).split()
CUT = time.time() - a.since_days * 86400
res, fail = {}, set()
def go(b, q):
    try:
        t = requests.get(f'https://{b}/jobs?q={quote(q)}', headers=UA, timeout=30).text
        d = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', t, re.S).group(1))
        return [dict(board=b, title=j.get('title'), company=(j.get('organization') or {}).get('name'), locs=j.get('locations'), url=j.get('url'),
                     created=j.get('createdAt'), pay=(j.get('compensationAmountMinCents'), j.get('compensationAmountMaxCents')))
                for j in d['props']['pageProps']['initialState']['jobs']['found'] if (j.get('createdAt') or 0) >= CUT]
    except Exception:
        fail.add(b); return []
with cf.ThreadPoolExecutor(12) as ex:
    for out in ex.map(lambda x: go(*x), [(b, q) for b in boards for q in QUERIES]):
        for j in out: res[(j['company'], j['title'])] = j
json.dump(list(res.values()), open('getro.json', 'w'), indent=1)
for j in res.values(): print(j['company'], '|', j['title'], '|', j['locs'], '|', (j['url'] or '')[:100], '|', j['pay'])
print(len(res), 'roles; failed boards:', sorted(fail) or 'none')
