import json
d='work/radar/2026-12-16/'
c=json.load(open(d+'candidates.json')); r=json.load(open(d+'record.json'))
L=c['candidates']
def show(n,s,g): print(n,'stated',s,'->',g,'OK' if s==g else 'MISMATCH')
show('candidates',27,len(L))
show('news',9,sum(x['kind']=='news' for x in L))
show('jobs',18,sum(x['kind']=='job' for x in L))
for ch,n in (('feed',6),('gnews',3),('linkedin-roster',2),('linkedin-search',16)):
    show(ch,n,sum(x['channel']==ch for x in L))
show('new leads',1,len(r['new_leads']))
show('roster',81,sum(r['roster'].values()))
show('linkedin ids',1,len(r['linkedin_ids_found']))
show('drafts',0,len(r['outreach_added']))
