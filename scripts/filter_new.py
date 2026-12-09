"""Drop listings already in the tracker (company + normalized title) and apply title filters.
Usage: python3 filter_new.py tracker.csv li.json     (works for li.json or getro.json)"""
import csv, json, sys, os
sys.path.insert(0, os.path.dirname(__file__)); from common import TITLE_RE, EXCLUDE_RE, LOC_OK_RE, norm
rows = list(csv.reader(open(sys.argv[1], encoding='utf-8')))
known = {(norm(r[1]), norm(r[2])) for r in rows[1:] if len(r) > 2}
count = {}
for r in rows[1:]:
    if len(r) > 1: count[norm(r[1])] = count.get(norm(r[1]), 0) + 1
items = json.load(open(sys.argv[2]))
for j in sorted(items, key=lambda j: j.get('company') or ''):
    t, co = j.get('title') or '', j.get('company') or ''
    if not TITLE_RE.search(t) or EXCLUDE_RE.search(t + ' ' + co) or (norm(co), norm(t)) in known: continue
    loc = j.get('loc') or str(j.get('locs'))
    print(j.get('id', ''), '|', co, '|', t, '|', loc, '|', j.get('date') or j.get('created'), '|', j.get('pay'),
          '| prior rows:', count.get(norm(co), 0), '' if LOC_OK_RE.search(loc) else 'LOCATION?')
