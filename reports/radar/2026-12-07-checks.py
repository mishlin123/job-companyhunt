"""Re-runnable checks for reports/radar/2026-12-07.md (python3 -I reports/radar/2026-12-07-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-12-07/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-12-07/"
cand = json.load(open(D + "candidates.json", encoding="utf-8"))
rec = json.load(open(D + "record.json", encoding="utf-8"))
leads = json.load(open(D + "leads.json", encoding="utf-8"))
err = open(D + "sweep.err", encoding="utf-8").read()
bad = 0


def chk(label, stated, actual):
    global bad
    ok = stated == actual
    bad += not ok
    print(f"{'OK ' if ok else 'DIFF'} {label}: stated {stated} / computed {actual}")


chk("weekday", "Monday", d.date(2026, 12, 7).strftime("%A"))
chk("new leads", ["APC"], rec["new_leads"])
chk("strong new leads", 0, sum(1 for l in leads["leads"] if l["company"] in rec["new_leads"] and l["fit"] == "strong"))
chk("updated leads", [], rec["updated_leads"])
chk("outreach drafts", 0, len(leads["outreach"]))
chk("drafts added", 0, len(rec["outreach_added"]))
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
cands = cand["candidates"]
chk("candidates", 32, len(cands))
chk("feeds", 7, c.get("feed", 0))
chk("Google News", 2, c.get("gnews", 0))
chk("roster channel", 0, c.get("linkedin-roster", 0))
chk("LinkedIn keyword search", 23, c.get("linkedin-search", 0))
chk("channels sum to candidates", 32, 7 + 2 + 23)
chk("sweep seconds", 743, round(cand["seconds"]["total"]))
chk("requests", 165, cand["requests"]["requests"])
chk("retries", 38, cand["requests"]["retries"])
chk("failures", 0, cand["requests"]["failed"])
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 22, int(m.group(1)))
chk("name searches done / needed", (40, 50), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 10, int(m.group(3)) - int(m.group(2)))
chk("ids found", [], rec["linkedin_ids_found"])
chk("roster size", 73, sum(rec["roster"].values()))
chk("roster new / watching", (10, 63), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 22, rec["roster_with_linkedin_id"])
posts = [x for x in cands if x.get("kind") == "job" and "VLE Therapeutics" in x.get("title", "")]
chk("startup postings", 1, len(posts))
chk("VLE ad posted", "2026-12-04", posts[0]["published"])
chk("APC LinkedIn id (quoted)", "3060064", str(posts[0].get("linkedin_company_id")))
chk("round-up total $M (quoted)", "232.7", re.search(r"raised \$([\d.]+) million", cands[0]["title"]).group(1))
chk("round-up deals sum $M", 232.7, round(183 + 21 + 20 + 6 + 2.7, 1))
chk("QML Pathology ads", 2, sum(1 for x in cands if x.get("company") == "QML Pathology"))
chk("RECRUITERS ads", 2, sum(1 for x in cands if x.get("company") == "RECRUITERS"))
news = [x for x in cands if x.get("kind") == "news"]
jobs = [x for x in cands if x.get("kind") == "job"]
chk("news / job candidates", (9, 23), (len(news), len(jobs)))
# jobs left out: Catalyx 1, Jumpstart 1, established 7 (Bio-Techne, Azenta, hVIVO, GE, Stryker, QML x2), other 13
chk("jobs kept + left out", len(jobs), 1 + 1 + 1 + 7 + 13)
# news: round-up 1, Bionomic 1, sandbox 1, Policy Picks 1, Traitomic/OnDemandBio/Tufts/Hershey/cell review 5
chk("news accounted for", len(news), 1 + 1 + 1 + 1 + 5)
print("all checks pass" if not bad else f"{bad} checks differ")
