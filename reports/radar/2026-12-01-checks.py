"""Re-runnable checks for reports/radar/2026-12-01.md (python3 -I reports/radar/2026-12-01-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-12-01/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-12-01/"
rep = open("reports/radar/2026-12-01.md", encoding="utf-8").read()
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


chk("weekday", "Tuesday", d.date(2026, 12, 1).strftime("%A"))
chk("new leads", ["HydRegen"], rec["new_leads"])
chk("strong new leads", 1, sum(1 for l in leads["leads"] if l["company"] in rec["new_leads"] and l["fit"] == "strong"))
chk("updated leads", ["BugBiome"], rec["updated_leads"])
chk("outreach drafts", 1, len(leads["outreach"]))
chk("outreach added", ["HydRegen"], rec["outreach_added"])
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
chk("candidates", 36, len(cand["candidates"]))
chk("feeds", 5, c.get("feed", 0))
chk("Google News", 8, c.get("gnews", 0))
chk("LinkedIn keyword search", 23, c.get("linkedin-search", 0))
chk("roster channel", 0, c.get("linkedin-roster", 0))
chk("sweep seconds", 700, cand["seconds"]["total"])
chk("requests", 161, cand["requests"]["requests"])
chk("retries", 34, cand["requests"]["retries"])
chk("failures", 0, cand["requests"]["failed"])
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 19, int(m.group(1)))
chk("name searches done / needed", (40, 49), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 9, int(m.group(3)) - int(m.group(2)))
chk("ids found", [], rec["linkedin_ids_found"])
chk("roster size", 69, sum(rec["roster"].values()))
chk("roster new / watching", (7, 62), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 19, rec["roster_with_linkedin_id"])
for o in leads["outreach"]:
    chk(f"{o['company']} note length (<300)", 269, len(o["draft"]))
    chk(f"{o['company']} draft quoted in report", True, o["draft"] in rep)
# 36 candidates = 4 BugBiome news (roster update) + 1 HydRegen ad + 31 left out
cands = cand["candidates"]
bug = sum(1 for x in cands if "BugBiome" in x.get("title", ""))
hyd = sum(1 for x in cands if x.get("company") == "HydRegen")
chk("BugBiome stories", 4, bug)
chk("HydRegen ads", 1, hyd)
chk("left out", 31, len(cands) - bug - hyd)
# 1 sub-bullet per left-out line; multi-item lines counted by hand: 1+1+2+1+11+7+8
chk("left-out items listed", 31, 1 + 1 + 2 + 1 + 11 + 7 + 8)
core = sum(1 for x in cands if x.get("company") == "Core Laboratories")
chk("Core Laboratories ads", 2, core)
print("all checks pass" if not bad else f"{bad} checks differ")
