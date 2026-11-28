"""Re-runnable checks for reports/radar/2026-11-29.md (python3 -I reports/radar/2026-11-29-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-11-29/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-11-29/"
rep = open("reports/radar/2026-11-29.md", encoding="utf-8").read()
cand = json.load(open(D + "candidates.json", encoding="utf-8"))
rec = json.load(open(D + "record.json", encoding="utf-8"))
leads = json.load(open(D + "leads.json", encoding="utf-8"))
bad = 0


def chk(label, stated, actual):
    global bad
    ok = stated == actual
    bad += not ok
    print(f"{'OK ' if ok else 'DIFF'} {label}: stated {stated} / computed {actual}")


chk("weekday", "Sunday", d.date(2026, 11, 29).strftime("%A"))
chk("new leads", 0, len(rec["new_leads"]))
chk("outreach drafts", 0, len(leads["outreach"]))
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
chk("candidates", 7, len(cand["candidates"]))
chk("LinkedIn keyword search", 7, c.get("linkedin-search", 0))
chk("feeds + Google News", 0, c.get("feed", 0) + c.get("gnews", 0))
chk("sweep seconds", 8638, cand["seconds"]["total"])
chk("LinkedIn seconds", 8543, cand["seconds"]["linkedin"])
chk("LinkedIn hours (1 dp)", 2.4, round(cand["seconds"]["linkedin"] / 3600, 1))
chk("requests", 146, cand["requests"]["requests"])
chk("retries", 31, cand["requests"]["retries"])
chk("failures", 2, cand["requests"]["failed"])
err = open(D + "sweep.err", encoding="utf-8").read()
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 19, int(m.group(1)))
chk("name searches done / needed", (40, 49), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 9, int(m.group(3)) - int(m.group(2)))
fails = re.findall(r"^warning: .*keywords=([^&]+)&", err, re.M)
chk("failed name searches", ["BiomeBank", "Marinova"], fails)
chk("ids found", [], rec["linkedin_ids_found"])
chk("roster size", 68, sum(rec["roster"].values()))
chk("roster new / watching", (6, 62), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 19, rec["roster_with_linkedin_id"])
chk("seen marked = candidates", 7, rec["seen_marked"])
chk("left-out items listed (7 candidates)", 7, rep.split("Checked and left out:")[1].count("\n  - "))
print("all checks pass" if not bad else f"{bad} checks differ")
