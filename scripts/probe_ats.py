"""Find a company's public Greenhouse/Ashby/Lever board and list its product and EM roles.
Usage: python3 probe_ats.py "Company Name" another-slug ..."""
import requests, sys, re
H = {'User-Agent': 'Mozilla/5.0'}
for n in sys.argv[1:]:
    found = False
    for s in {n.lower(), n.lower().replace(' ', ''), n.lower().replace(' ', '-')}:
        for kind, u in (('greenhouse', f'https://boards-api.greenhouse.io/v1/boards/{s}/jobs'),
                        ('ashby', f'https://api.ashbyhq.com/posting-api/job-board/{s}?includeCompensation=true'),
                        ('lever', f'https://api.lever.co/v0/postings/{s}?mode=json')):
            try:
                r = requests.get(u, headers=H, timeout=20)
                d = r.json() if r.status_code == 200 else None
            except Exception: d = None
            jobs = (d.get('jobs', []) if isinstance(d, dict) else d) or []
            if not jobs: continue
            found = True; print(f'{n}: {kind} slug "{s}" ({len(jobs)} jobs)')
            for j in jobs:
                t = j.get('title') or j.get('text') or ''
                if re.search(r'product|engineering manager|head of eng|director of eng', t, re.I):
                    loc = (j.get('location') or {}).get('name') if kind == 'greenhouse' else (j.get('location') if kind == 'ashby' else (j.get('categories') or {}).get('location'))
                    print('   ', j.get('id'), '|', t, '|', loc, '|', j.get('first_published') or j.get('publishedAt') or j.get('createdAt'))
    if not found: print(f'{n}: no public Greenhouse, Ashby or Lever board found')
