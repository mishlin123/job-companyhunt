"""Checks for reports/radar/2026-12-09.md (python3 -I reports/radar/2026-12-09-checks.py), run from repo root."""
import json, re
D = "work/radar/2026-12-09/"
cand = json.load(open(D + "candidates.json")); rec = json.load(open(D + "record.json"))
c = cand["counts"]
for l, s, a in [("candidates", 13, len(cand["candidates"])), ("feed", 1, c["feed"]), ("gnews", 3, c["gnews"]),
    ("search", 9, c["linkedin-search"]), ("seconds", 648, round(cand["seconds"]["total"])),
    ("requests", 143, cand["requests"]["requests"]), ("retries", 27, cand["requests"]["retries"]), ("failed", 0, cand["requests"]["failed"]),
    ("roster", 74, sum(rec["roster"].values())), ("with id", 23, rec["roster_with_linkedin_id"]),
    ("new leads", ["Kinisla"], rec["new_leads"]), ("drafts", [], rec["outreach_added"])]:
    print("OK " if s == a else "DIFF", l, s, a)
