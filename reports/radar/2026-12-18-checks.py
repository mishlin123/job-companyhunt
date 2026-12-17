import json
d='work/radar/2026-12-18/'
c=json.load(open(d+'candidates.json')); r=json.load(open(d+'record.json'))
L=c['candidates']
def show(n,s,g): print(n,'stated',s,'->',g,'OK' if s==g else 'MISMATCH')
show('candidates',31,len(L))
show('news',12,sum(x['kind']=='news' for x in L))
show('jobs',19,sum(x['kind']=='job' for x in L))
for ch,n in (('feed',6),('gnews',6),('linkedin-roster',1),('linkedin-search',18)):
    show(ch,n,sum(x['channel']==ch for x in L))
show('requests',173,c['requests']['requests'])
show('retries',44,c['requests']['retries'])
show('failed',0,c['requests']['failed'])
show('new leads',1,len(r['new_leads']))
show('updated',2,len(r['updated_leads']))
show('roster',84,sum(r['roster'].values()))
show('linkedin ids',1,len(r['linkedin_ids_found']))
show('drafts',0,len(r['outreach_added']))
show('held',0,r['outreach_held'])
