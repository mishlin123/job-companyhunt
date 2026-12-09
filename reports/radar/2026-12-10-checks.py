import json
c=json.load(open('work/radar/2026-12-10/candidates.json'))
r=json.load(open('work/radar/2026-12-10/record.json'))
l=json.load(open('work/radar/2026-12-10/leads.json'))
c=c if isinstance(c,list) else c.get('candidates',c)
print('new leads', 1, len(r['new_leads']))
print('strong', 1, sum(1 for x in l['leads'] if x['company'] in r['new_leads'] and x['fit']=='strong'))
print('candidates', 37, len(c))
from collections import Counter
print(Counter(x.get('channel','news') for x in c))
print('drafts', 1, len(r['outreach_added']))
for o in l['outreach']: print('note length', len(o['draft']))
print('roster after', 75, sum(r['roster'].values()))
