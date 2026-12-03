"""Re-runnable checks for reports/radar/2026-12-04.md (python3 -I reports/radar/2026-12-04-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-12-04/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-12-04/"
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


chk("weekday", "Friday", d.date(2026, 12, 4).strftime("%A"))
chk("new leads", ["HTS Labs"], rec["new_leads"])
chk("strong new leads", 0, sum(1 for l in leads["leads"] if l["company"] in rec["new_leads"] and l["fit"] == "strong"))
chk("updated leads", ["MiAlgae", "PicturaBio"], rec["updated_leads"])
chk("outreach drafts", 0, len(leads["outreach"]))
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
cands = cand["candidates"]
chk("candidates", 23, len(cands))
chk("feeds", 5, c.get("feed", 0))
chk("Google News", 4, c.get("gnews", 0))
chk("roster channel", 3, c.get("linkedin-roster", 0))
chk("LinkedIn keyword search", 11, c.get("linkedin-search", 0))
chk("sweep seconds", 568, round(cand["seconds"]["total"]))
chk("requests", 133, cand["requests"]["requests"])
chk("retries", 13, cand["requests"]["retries"])
chk("failures", 0, cand["requests"]["failed"])
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 20, int(m.group(1)))
chk("name searches done / needed", (40, 51), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 11, int(m.group(3)) - int(m.group(2)))
chk("ids found", ["Blue Beagle Bio", "MiAlgae"], rec["linkedin_ids_found"])
chk("roster size", 72, sum(rec["roster"].values()))
chk("roster new / watching", (9, 63), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 22, rec["roster_with_linkedin_id"])
posts = [x for x in cands if x.get("kind") == "job" and x.get("lead") in ("MiAlgae", "PicturaBio")]
chk("startup postings", 3, len(posts))
planted = sum(1 for x in cands if "planted" in x.get("title", "").lower())
chk("Planted stories", 3, planted)
viatris = sum(1 for x in cands if x.get("company") == "Viatris")
chk("Viatris ads", 2, viatris)
kept = 4  # HTS story, MiAlgae ad, 2 PicturaBio ads
# left out: Planted 3, Nestle 1, Gritstone 1, IndexBox 1, seaweed beef 1, Austin 1, established jobs 11
chk("left out", len(cands) - kept, 3 + 1 + 1 + 1 + 1 + 1 + 11)
chk("Nestle A$M (quoted)", 76, int(re.search(r"invests (\d+)m Australian", cands[4]["snippet"]).group(1)))
print("all checks pass" if not bad else f"{bad} checks differ")
