"""Build the ATS company list from links in the tracker CSV plus extras.
Usage: python3 build_slugs.py tracker.csv [--gh a,b] [--ash x,y] [--lev p,q]  -> slugs.json"""
import csv, re, json, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument('tracker'); ap.add_argument('--gh', default=''); ap.add_argument('--ash', default=''); ap.add_argument('--lev', default='')
a = ap.parse_args()
gh, ash, lev = set(), set(), set()
for row in csv.reader(open(a.tracker, encoding='utf-8')):
    for f in row:
        gh.update(m.lower() for m in re.findall(r'(?:boards|job-boards)\.greenhouse\.io/(?:embed/job_app\?for=)?([A-Za-z0-9_-]+)', f))
        ash.update(re.findall(r'jobs\.ashbyhq\.com/([A-Za-z0-9_.%-]+)', f))
        lev.update(m.lower() for m in re.findall(r'jobs\.lever\.co/([A-Za-z0-9_.-]+)', f))
gh -= {'embed', 'v1'}
for s, extra in ((gh, a.gh), (ash, a.ash), (lev, a.lev)):
    s.update(x.strip() for x in extra.split(',') if x.strip())
json.dump({'gh': sorted(gh), 'ash': sorted(ash), 'lev': sorted(lev)}, open('slugs.json', 'w'))
print(f'greenhouse {len(gh)}, ashby {len(ash)}, lever {len(lev)} -> slugs.json')
