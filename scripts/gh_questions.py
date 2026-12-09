"""List a Greenhouse form's questions, field names and option labels. Usage: python3 gh_questions.py <org> <job_id>"""
import requests, sys
j = requests.get(f'https://boards-api.greenhouse.io/v1/boards/{sys.argv[1]}/jobs/{sys.argv[2]}?questions=true', headers={'User-Agent': 'x'}).json()
for q in j.get('questions', []):
    f = q['fields'][0]
    print('*' if q['required'] else ' ', q['label'][:160], '|', f['type'], f['name'], '|', [v['label'] for v in f.get('values', [])][:10])
for c in j.get('compliance') or []:
    for q in c.get('questions', []): print('  COMPLIANCE:', q['label'][:80])
if j.get('demographic_questions'): print('  Has demographic questions (expect a required consent checkbox).')
