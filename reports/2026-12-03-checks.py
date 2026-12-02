"""Checks the numbers and dates stated in reports/2026-12-03-careers.md.
Run from the repo root: python3 -I reports/2026-12-03-checks.py"""
import collections, datetime as dt, json, os

S = json.load(open("work/summary.json")) if os.path.exists("work/summary.json") else None
ok = True


def check(label, stated, computed):
    global ok
    flag = "OK " if stated == computed else "DIFF"
    if stated != computed:
        ok = False
    print(f"{flag} {label}: stated {stated!r}, computed {computed!r}")


today = dt.date(2026, 12, 3)
check("run date weekday", "Thursday", today.strftime("%A"))
check("two-week window end", "17 Dec", (today + dt.timedelta(days=14)).strftime("%-d %b"))
for s, wd in [("2026-12-04", "Fri"), ("2026-12-06", "Sun"), ("2026-12-07", "Mon"), ("2026-12-08", "Tue"),
              ("2026-12-11", "Fri"), ("2026-12-13", "Sun"), ("2026-12-15", "Tue"), ("2026-12-18", "Fri"),
              ("2026-12-30", "Wed"), ("2027-01-03", "Sun"), ("2027-01-11", "Mon"), ("2027-02-02", "Tue")]:
    check(f"weekday of {s}", wd, dt.date.fromisoformat(s).strftime("%a"))

if S:
    fits = collections.Counter(r["fit"] for r in S["new_roles"])
    check("new roles", 17, len(S["new_roles"]))
    check("new strong", 2, fits["strong"])
    check("new possible", 4, fits["possible"])
    check("new signal", 11, fits["signal"])
    check("applications this week", 0, S["applications"]["this_week"])
    check("weekly target", 8, S["applications"]["weekly_target"])
    check("applications total", 41, S["applications"]["total"])
    check("signal still open", 37, sum(r["fit"] == "signal" for r in S["still_open"]))
    check("closed roles", 44, len(S["closed"]))
    check("companies checked", 347, S["companies_checked"] if isinstance(S["companies_checked"], int) else len(S["companies_checked"]))
    check("companies failed", 0, len(S["companies_failed"]))
    within = [r for r in S["deadlines_soon"] if dt.date.fromisoformat(r["closes"]) <= today + dt.timedelta(days=14)]
    check("deadlines_soon within 2 weeks (+AGRF added by hand)", 8, len(within) + 1)
    mhra = [r for r in S["new_roles"] if r["company"].startswith("MHRA")][0]
    check("MHRA closes", "2026-12-15", mhra["closes"])
    check("MHRA salary in notes", True, "£35,379" in mhra["notes"])
    cbt = [r for r in S["new_roles"] if r["company"] == "CBTax"][0]
    check("CBTax apply-by and AC dates in notes", True, "16 Feb 2027 (apply by 2 Feb)" in cbt["notes"])

# WebSearch calls per batch, from the batch replies
ws = {1: 7, 2: 7, 3: 6, 4: 7, 5: 5, 6: 6, 7: 7, 8: 7, 9: 5, 10: 7, 11: 7, 12: 6, 13: 5, 14: 5, 15: 6, 16: 7, 17: 7, 18: 7, 19: 7, 20: 7}
check("WebSearch total", 128, sum(ws.values()))
check("WebSearch budget", 140, 7 * len(ws))
check("WebSearch min-max per batch", (5, 7), (min(ws.values()), max(ws.values())))

for site, stated in (("AU", 209), ("NZ", 38)):
    p = f"work/seek-{site}.txt"
    if os.path.exists(p):
        n = sum(1 for l in open(p) if l.strip() and not l.startswith("#"))
        check(f"SEEK {site} listings", stated, n)

if os.path.exists("work/board/roles.json"):
    check("board roles", 1286, len(json.load(open("work/board/roles.json"))["roles"]))

print("ALL OK" if ok else "SOME NUMBERS DIFFER")
