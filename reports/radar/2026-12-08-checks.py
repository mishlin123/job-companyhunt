"""Checks for reports/radar/2026-12-08.md (python3 -I reports/radar/2026-12-08-checks.py), run from repo root."""
import json, re
D = "work/radar/2026-12-08/"
cand = json.load(open(D + "candidates.json")); rec = json.load(open(D + "record.json"))
err = open(D + "sweep.err").read()
c = cand["counts"]
for l, s, a in [("candidates", 23, len(cand["candidates"])), ("feed", 3, c["feed"]), ("gnews", 4, c["gnews"]),
    ("roster ch", 3, c["linkedin-roster"]), ("search", 13, c["linkedin-search"]), ("seconds", 773, round(cand["seconds"]["total"])),
    ("requests", 166, cand["requests"]["requests"]), ("retries", 46, cand["requests"]["retries"]), ("failed", 0, cand["requests"]["failed"]),
    ("roster", 73, sum(rec["roster"].values())), ("new", 9, rec["roster"]["new"]), ("watching", 64, rec["roster"]["watching"]),
    ("new leads", [], rec["new_leads"]), ("drafts", [], rec["outreach_added"])]:
    print("OK " if s == a else "DIFF", l, s, a)
m = re.findall(r"(\d+) leads by id, (\d+) of (\d+) by name, (\d+) ids found", err)[-1]
print(m)
