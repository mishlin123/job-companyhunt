import json, re
d='work/radar/2026-12-14/'
c=json.load(open(d+'candidates.json')); r=json.load(open(d+'record.json')); l=json.load(open(d+'leads.json'))
L=c['candidates']; rep=open('reports/radar/2026-12-14.md').read()
def show(n,stated,got): print(n,'stated',stated,'->',got,'OK' if stated==got else 'MISMATCH')
show('candidates',9,len(L))
show('news',0,sum(x['kind']=='news' for x in L))
show('jobs',9,sum(x['kind']=='job' for x in L))
show('all linkedin search',9,sum(x['channel']=='linkedin-search' for x in L))
show('retries',36,int(re.search(r'(\d+) retries',c['warnings'][0]).group(1)))
show('new leads',1,len(r['new_leads']))
show('strong leads',1,sum(x['fit']=='strong' for x in l['leads']))
show('drafts',1,len(l['outreach']))
show('held',1,r['outreach_held'])
show('roster',79,sum(r['roster'].values()))
show('linkedin ids',0,len(r['linkedin_ids_found']))
for o in l['outreach']:
    print('note length',len(o['draft']),'OK' if len(o['draft'])<300 else 'TOO LONG', 'in report' if o['draft'] in rep else 'NOT IN REPORT')
