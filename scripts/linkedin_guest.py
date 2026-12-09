"""Read-only LinkedIn guest job search (no sign-in). Usage: python3 linkedin_guest.py [--locations "United States,New York"] [--hours 48]  -> li.json"""
import requests, re, html, json, time, itertools, argparse, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__)); from common import QUERIES
ap = argparse.ArgumentParser(); ap.add_argument('--locations', default='United States'); ap.add_argument('--hours', type=int, default=48); a = ap.parse_args()
seen = {}
for q, l in itertools.product(QUERIES, a.locations.split(',')):
    for start in (0, 25, 50):
        u = (f'https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords={quote(q)}'
             f'&location={quote(l.strip())}&f_TPR=r{a.hours*3600}&start={start}')
        try: t = requests.get(u, headers={'User-Agent': 'Mozilla/5.0'}, timeout=30).text
        except Exception as e: print('error', e); continue
        n = 0
        for c in t.split('<li>'):
            m = re.search(r'jobs/view/[^"]*?-(\d{8,})', c)
            if not m: continue
            n += 1
            g = lambda p: (re.search(p, c, re.S) or [None, ''])[1]
            seen[m.group(1)] = dict(id=m.group(1), title=html.unescape(g(r'base-search-card__title">\s*(.*?)\s*</h3>')),
                company=html.unescape(re.sub(r'<[^>]+>', '', g(r'base-search-card__subtitle">(.*?)</h4>'))).strip(),
                loc=g(r'job-search-card__location">\s*(.*?)\s*</span>'), date=g(r'datetime="([^"]+)"'),
                pay=html.unescape(re.sub(r'\s+', ' ', g(r'job-search-card__salary-info">\s*(.*?)\s*</span>'))), q=q)
        if n < 10: break
        time.sleep(0.5)
json.dump(list(seen.values()), open('li.json', 'w'), indent=1)
print(len(seen), 'listings -> li.json')
