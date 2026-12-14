import json, csv
d='work/radar/2026-12-15/'
c=json.load(open(d+'candidates.json')); r=json.load(open(d+'record.json')); l=json.load(open(d+'leads.json'))
L=c['candidates']; rep=open('reports/radar/2026-12-15.md').read()
def show(n,stated,got): print(n,'stated',stated,'->',got,'OK' if stated==got else 'MISMATCH')
show('candidates',24,len(L))
show('news',8,sum(x['kind']=='news' for x in L))
show('jobs',16,sum(x['kind']=='job' for x in L))
for ch,n in (('feed',4),('gnews',4),('linkedin-roster',3),('linkedin-search',13)):
    show(ch,n,sum(x['channel']==ch for x in L))
show('requests',{'requests':153,'retries':31,'failed':1},c['requests'])
show('new leads',1,len(r['new_leads']))
show('strong new leads',0,sum(x.get('fit')=='strong' for x in l['leads']))
show('new drafts',0,len(l['outreach']))
show('held draft added',['Imperagen'],r['outreach_added'])
show('held now',0,r['outreach_held'])
show('roster',80,sum(r['roster'].values()))
show('linkedin ids',0,len(r['linkedin_ids_found']))
print('warnings',c['warnings'])
