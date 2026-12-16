import json
d='work/radar/2026-12-17/'
c=json.load(open(d+'candidates.json')); r=json.load(open(d+'record.json'))
L=c['candidates']
def show(n,s,g): print(n,'stated',s,'->',g,'OK' if s==g else 'MISMATCH')
show('candidates',17,len(L))
show('news',9,sum(x['kind']=='news' for x in L))
show('jobs',8,sum(x['kind']=='job' for x in L))
for ch,n in (('feed',4),('gnews',5),('linkedin-roster',1),('linkedin-search',7)):
    show(ch,n,sum(x['channel']==ch for x in L))
show('requests',153,c['requests']['requests'])
show('retries',36,c['requests']['retries'])
show('failed',0,c['requests']['failed'])
show('new leads',2,len(r['new_leads']))
show('roster',83,sum(r['roster'].values()))
show('linkedin ids',0,len(r['linkedin_ids_found']))
show('drafts',0,len(r['outreach_added']))
show('held',0,r['outreach_held'])
