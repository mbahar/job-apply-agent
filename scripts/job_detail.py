"""Show a posting's location, pay and red-flag keywords. Usage: python3 job_detail.py gh|ash <org> <job_id>"""
import requests, re, html, sys, json
H = {'User-Agent': 'Mozilla/5.0'}
strip = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(html.unescape(s or ''))))
kind, org, jid = sys.argv[1:4]
if kind == 'ash':
    j = next(j for j in requests.get(f'https://api.ashbyhq.com/posting-api/job-board/{org}?includeCompensation=true', headers=H).json()['jobs'] if j['id'] == jid)
    info = dict(title=j['title'], loc=j['location'], workplace=j.get('workplaceType'), remote=j.get('isRemote'),
                comp=(j.get('compensation') or {}).get('compensationTierSummary'), published=j['publishedAt'], url=j['jobUrl'])
    desc = strip(j.get('descriptionHtml'))
else:
    j = requests.get(f'https://boards-api.greenhouse.io/v1/boards/{org}/jobs/{jid}?pay_transparency=true', headers=H).json()
    info = dict(title=j['title'], loc=j['location']['name'], published=j.get('first_published'), url=j['absolute_url'],
                pay=[(p.get('title'), (p.get('min_cents') or 0) / 100, (p.get('max_cents') or 0) / 100) for p in j.get('pay_input_ranges') or []])
    desc = strip(j.get('content'))
print(json.dumps(info, indent=1))
print('PAY MENTIONS:', re.findall(r'[^.]{0,80}\$\s?\d{2,3}[,.]?\d{0,3}[kK]?[^.]{0,80}', desc)[:4])
for kw in ('remote', 'hybrid', 'in-office', 'relocat', 'citizen', 'clearance', 'ITAR', 'time zone', 'Eastern', 'years of experience'):
    for m in list(re.finditer(kw, desc, re.I))[:2]: print(f'[{kw}]', desc[max(0, m.start()-100):m.start()+140])
print('DESCRIPTION:', desc[:1200])
