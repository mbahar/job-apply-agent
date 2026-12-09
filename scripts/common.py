"""Shared settings for the job-search scripts. Edit TITLE_RE / EXCLUDE_RE / QUERIES for your own target roles."""
import re
UA = {'User-Agent': 'Mozilla/5.0 (job-search-autopilot)'}
# Titles to keep (case-insensitive). Default: senior product leadership + engineering management.
TITLE_RE = re.compile(
    r'(principal|staff|lead|group|director|head|vp|vice president|founding|chief).*(product)'
    r'|product.*(lead|director|head)'
    r'|engineering manager|manager,? (software )?engineering|head of engineering|director,? (of )?(software )?engineering',
    re.I)
# Titles or companies to drop. Add your excluded employers here too.
EXCLUDE_RE = re.compile(
    r'marketing|designer|design\b|program manager|project manager|operations|owner|analyst|sales|account|counsel|recruit'
    r'|hardware|mechanical|electrical|manufacturing|quality|clinical|construction|civil', re.I)
# Search phrases for LinkedIn and VC boards.
QUERIES = ["principal product manager", "staff product manager", "director of product", "head of product",
           "vp of product", "group product manager", "lead product manager", "founding product manager",
           "engineering manager", "head of engineering"]
# Location acceptance for quick flagging (edit for your rules).
LOC_OK_RE = re.compile(r'United States|Remote', re.I)  # add your state, e.g. |California|\bCA\b
def norm(s): return re.sub(r'[^a-z0-9]', '', (s or '').lower())
