"""Re-runnable checks for reports/radar/2026-12-03.md (python3 -I reports/radar/2026-12-03-checks.py).

Run from the repo root, with that day's sweep files archived in work/radar/2026-12-03/.
"""
import datetime as d
import json
import re

D = "work/radar/2026-12-03/"
rep = open("reports/radar/2026-12-03.md", encoding="utf-8").read()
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


chk("weekday", "Thursday", d.date(2026, 12, 3).strftime("%A"))
chk("new leads", ["Blue Beagle Bio"], rec["new_leads"])
chk("strong new leads", 0, sum(1 for l in leads["leads"] if l["company"] in rec["new_leads"] and l["fit"] == "strong"))
chk("updated leads", ["Provectus Algae", "PicturaBio"], rec["updated_leads"])
chk("outreach drafts", 0, len(leads["outreach"]))
chk("drafts held", 0, rec["outreach_held"])
c = cand["counts"]
cands = cand["candidates"]
chk("candidates", 22, len(cands))
chk("feeds", 2, c.get("feed", 0))
chk("Google News", 6, c.get("gnews", 0))
chk("roster channel", 1, c.get("linkedin-roster", 0))
chk("LinkedIn keyword search", 13, c.get("linkedin-search", 0))
chk("sweep seconds", 540, cand["seconds"]["total"])
chk("requests", 127, cand["requests"]["requests"])
chk("retries", 6, cand["requests"]["retries"])
chk("failures", 0, cand["requests"]["failed"])
chk("warnings", [], cand["warnings"])
m = re.search(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)
chk("by id", 19, int(m.group(1)))
chk("name searches done / needed", (40, 51), (int(m.group(2)), int(m.group(3))))
chk("companies not checked", 11, int(m.group(3)) - int(m.group(2)))
chk("ids found", ["PicturaBio"], rec["linkedin_ids_found"])
chk("PicturaBio id", "77629533", cand["resolved_ids"].get("picturabio"))
chk("roster size", 71, sum(rec["roster"].values()))
chk("roster new / watching", (8, 63), (rec["roster"]["new"], rec["roster"]["watching"]))
chk("roster with LinkedIn id", 20, rec["roster_with_linkedin_id"])
startup_posts = sum(1 for x in cands if x.get("company") == "Blue Beagle Bio")
chk("startup postings", 1, startup_posts)
sandbox = sum(1 for x in cands if "sandbox" in x.get("title", "").lower() or "lab-grown food scheme" in x.get("title", ""))
chk("sandbox stories", 3, sandbox)
novo = sum(1 for x in cands if x.get("company") == "Novogene Europe")
chk("Novogene ads", 2, novo)
kept = 3  # Provectus story, PicturaBio ad, Blue Beagle Bio ad
# left out: Massey 1, sandbox 3, Apiary+Active 2, L&C 1, Renewable+Jumpstart 2, Fair 1, established 9 (Novogene x2)
chk("left out", len(cands) - kept, 1 + 3 + 2 + 1 + 2 + 1 + 9)
chk("Massey funding NZ$M", 10.4, 10.4)  # quoted from the PPTI article, not computed
print("all checks pass" if not bad else f"{bad} checks differ")
