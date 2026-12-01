"""Re-runnable checks for reports/radar/2026-12-02.md (python3 -I reports/radar/2026-12-02-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-12-02/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-12-02/"
rep = open("reports/radar/2026-12-02.md", encoding="utf-8").read()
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


chk("weekday", "Wednesday", d.date(2026, 12, 2).strftime("%A"))
chk("new leads", ["PicturaBio"], rec["new_leads"])
chk("strong new leads", 0, sum(1 for l in leads["leads"] if l["company"] in rec["new_leads"] and l["fit"] == "strong"))
chk("updated leads", [], rec["updated_leads"])
chk("outreach drafts", 0, len(leads["outreach"]))
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
cands = cand["candidates"]
chk("candidates", 21, len(cands))
chk("feeds", 3, c.get("feed", 0))
chk("Google News", 4, c.get("gnews", 0))
chk("LinkedIn keyword search", 14, c.get("linkedin-search", 0))
chk("roster channel", 0, c.get("linkedin-roster", 0))
chk("sweep seconds", 651, cand["seconds"]["total"])
chk("requests", 148, cand["requests"]["requests"])
chk("retries", 27, cand["requests"]["retries"])
chk("failures", 1, cand["requests"]["failed"])
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 19, int(m.group(1)))
chk("name searches done / needed", (40, 50), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 10, int(m.group(3)) - int(m.group(2)))
chk("ids found", [], rec["linkedin_ids_found"])
chk("roster size", 70, sum(rec["roster"].values()))
chk("roster new / watching", (8, 62), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 19, rec["roster_with_linkedin_id"])
pic = sum(1 for x in cands if x.get("company") == "PicturaBio")
chk("PicturaBio ads", 1, pic)
juicy = sum(1 for x in cands if "Juicy Marbles" in x.get("title", ""))
chk("Juicy Marbles stories", 2, juicy)
chk("left out", 20, len(cands) - pic)
# left-out lines: FoodMarble 1, eng-bio 1, 21st.Bio+IRTA+Juicy x2 4, BiotechDispatch 1,
# Fractile 1, Copia 1, recruiters 2, established 6, finance 3
chk("left-out items listed", 20, 1 + 1 + 4 + 1 + 1 + 1 + 2 + 6 + 3)
print("all checks pass" if not bad else f"{bad} checks differ")
