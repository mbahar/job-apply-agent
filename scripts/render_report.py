"""Render the daily report email from a run_results.json file (schema: templates/run_results.example.json).
Usage: python3 render_report.py run_results.json --tracker-url URL [--out report.html]
Prints the subject line on stdout and writes the HTML body. Agent-neutral: send the HTML with any email tool."""
import json, html, argparse
ap = argparse.ArgumentParser(); ap.add_argument('results'); ap.add_argument('--tracker-url', default=''); ap.add_argument('--out', default='report.html')
a = ap.parse_args()
d = json.load(open(a.results, encoding='utf-8'))
roles = d.get('roles', [])
by = lambda s: [r for r in roles if r.get('status') == s]
applied, blocked, portal, backlog = by('applied'), by('not_applied'), by('portal'), by('backlog_closed')
eligible = len(applied) + len(blocked) + len(portal) + len(backlog)
e = lambda s: html.escape(str(s or ''))
ACCENT, GREY, LINK = '#2e7d4f', '#8a8a8a', '#1a4d8f'
def card(r, label, color, body):
    return (f'<table width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #d9d9d9;margin:0 0 12px 0;border-collapse:collapse">'
            f'<tr><td bgcolor="{color}" style="color:#ffffff;font:bold 12px Arial,sans-serif;padding:6px 10px">{label} &middot; {e(r.get("track"))}</td></tr>'
            f'<tr><td style="padding:10px;font:14px Arial,sans-serif;color:#222"><a href="{e(r.get("link"))}" style="color:{LINK};font-weight:bold;text-decoration:none">'
            f'{e(r.get("company"))} &mdash; {e(r.get("role"))}</a><br><span style="color:#555;font-size:13px">{e(r.get("location"))} &middot; {e(r.get("pay"))}</span>'
            f'<br><span style="font-size:13px">{e(body)}</span></td></tr></table>')
h3 = lambda t, c=GREY: f'<h3 style="font:bold 16px Arial,sans-serif;border-bottom:2px solid {c};padding-bottom:4px">{t}</h3>'
tl = f'<a href="{e(a.tracker_url)}" style="color:{LINK}">Job Search Tracker</a>' if a.tracker_url else 'the tracker'
tracks = {}
for r in applied: tracks[r.get('track', '?')] = tracks.get(r.get('track', '?'), 0) + 1
split = ', '.join(f'{n} {t}' for t, n in tracks.items())
P = ['<div style="max-width:640px;margin:0 auto;font:14px Arial,sans-serif;color:#222">']
if not applied and not blocked:
    P.append(f'<p>No roles were applied to on {e(d.get("date"))}. {len(by("screened_out"))} roles were reviewed and screened out; see {tl}.</p></div>')
else:
    P.append(f'<p style="font-size:15px">This run applied to <b>{len(applied)} roles</b>{" (" + split + ")" if split else ""}, each confirmed on the employer\'s own page. '
             f'{len(blocked)} need you, {len(portal)} are on account portals, and {len(backlog)} backlog roles were closed. Tracker: {tl}.</p>')
    P.append(h3(f'APPLIED ({len(applied)})', ACCENT))
    P += [card(r, 'APPLIED &mdash; confirmation received', ACCENT, r.get('note')) for r in applied]
    if blocked:
        P.append(h3(f'NOT APPLIED &mdash; waiting for you ({len(blocked)})'))
        P += [card(r, 'NOT APPLIED', GREY, r.get('blocker')) for r in blocked]
    if portal:
        P.append(f'<h3 style="font:bold 15px Arial,sans-serif">Account portals ({len(portal)})</h3><ul style="font-size:13px;padding-left:18px">')
        P += [f'<li><a href="{e(r.get("link"))}" style="color:{LINK}">{e(r.get("company"))}</a>: {e(r.get("role"))} ({e(r.get("location"))})</li>' for r in portal]
        P.append('</ul>')
    if backlog:
        P.append(f'<h3 style="font:bold 15px Arial,sans-serif">Backlog closed ({len(backlog)})</h3><ul style="font-size:13px;padding-left:18px">')
        P += [f'<li><a href="{e(r.get("link"))}" style="color:{LINK}">{e(r.get("company"))}</a>: {e(r.get("role"))}. {e(r.get("blocker"))}</li>' for r in backlog]
        P.append('</ul>')
    for title, key in (('Answers that were guesses', 'guesses'), ('Things forms revealed', 'revealed')):
        if d.get(key):
            P.append(f'<h3 style="font:bold 15px Arial,sans-serif">{title}</h3><ul style="font-size:13px;padding-left:18px">' + ''.join(f'<li>{e(x)}</li>' for x in d[key]) + '</ul>')
    if d.get('standing_answers'):
        P.append(f'<h3 style="font:bold 15px Arial,sans-serif">Standing answers used</h3><p style="font-size:13px">{e(d["standing_answers"])}</p>')
    P.append(f'<h3 style="font:bold 15px Arial,sans-serif">Sources</h3><p style="font-size:13px">Swept: {e(d.get("sources_swept"))}. Skipped or failed: {e(d.get("sources_skipped") or "none")}.</p>')
    P.append(f'<p style="font-size:13px">Tracker: {tl}</p></div>')
open(a.out, 'w', encoding='utf-8').write(''.join(P))
names = ', '.join(r.get('company', '') for r in applied)
print(f'{len(applied)} of {eligible} applied' + (f' — {names}' if names else ''))
