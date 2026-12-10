import json
c=json.load(open('work/radar/2026-12-11/candidates.json'))
r=json.load(open('work/radar/2026-12-11/record.json'))
L=c if isinstance(c,list) else c.get('candidates',[])
print('candidates stated 22 ->',len(L))
print('new leads stated 1 ->',len(r['new_leads']))
print('drafts stated 0 ->',len(r['outreach_added']))
print('roster stated 76 ->',sum(r['roster'].values()))
