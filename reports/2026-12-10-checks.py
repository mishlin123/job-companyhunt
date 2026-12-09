"""Checks the numbers and dates stated in reports/2026-12-10-careers.md.
Run from the repo root: python3 -I reports/2026-12-10-checks.py"""
import collections, datetime as dt, json, os

S = json.load(open("work/summary.json")) if os.path.exists("work/summary.json") else None
ok = True


def check(label, stated, computed):
    global ok
    flag = "OK " if stated == computed else "DIFF"
    if stated != computed:
        ok = False
    print(f"{flag} {label}: stated {stated!r}, computed {computed!r}")


today = dt.date(2026, 12, 10)
check("run date weekday", "Thursday", today.strftime("%A"))
check("two-week window end", "24 Dec", (today + dt.timedelta(days=14)).strftime("%-d %b"))
for s, wd in [("2026-12-10", "Thu"), ("2026-12-11", "Fri"), ("2026-12-13", "Sun"), ("2026-12-14", "Mon"),
              ("2026-12-15", "Tue"), ("2026-12-16", "Wed"), ("2026-12-18", "Fri"), ("2026-12-20", "Sun"),
              ("2026-12-22", "Tue"), ("2027-01-11", "Mon"), ("2027-02-28", "Sun")]:
    check(f"weekday of {s}", wd, dt.date.fromisoformat(s).strftime("%a"))

if S:
    fits = collections.Counter(r["fit"] for r in S["new_roles"])
    check("new roles", 21, len(S["new_roles"]))
    check("new strong", 0, fits["strong"])
    check("new possible", 11, fits["possible"])
    check("new signal", 10, fits["signal"])
    check("applications last 4 weeks", 0, S["applications"]["last_4_weeks"])
    check("weekly target", 8, S["applications"]["weekly_target"])
    check("companies checked", 347, S["companies_checked"] if isinstance(S["companies_checked"], int) else len(S["companies_checked"]))
    check("companies failed", 0, len(S["companies_failed"]))
    check("companies not reported", 0, len(S["companies_not_reported"]))
    window = [r for r in S["deadlines_soon"] if dt.date.fromisoformat(r["closes"]) <= today + dt.timedelta(days=14)]
    check("career-route roles closing in window (table rows)", 8, len(window))
    check("deadlines in 6 weeks", 15, len(S["deadlines_soon"]))
    check("apply queue rows", 25, len(S["apply_queue"]))
    check("still open", 83, len(S["still_open"]))
    check("applied list", 21, len(S["applied"]))
    bain = [r for r in S["just_opened"] if r["company"].startswith("Bain")][0]
    check("Bain closes", "2027-02-28", bain["closes"])
    mhra = [r for r in S["deadlines_soon"] if r["company"].startswith("MHRA")][0]
    check("MHRA DAQ closes", "2026-12-15", mhra["closes"])
    mha = [r for r in S["applied"] if r["company"] == "MHA"][0]
    check("MHA closes", "2027-01-11", mha["closes"])
    ukhsa = [r for r in S["new_roles"] if r["company"].startswith("UK Health Security")][0]
    check("UKHSA salary in notes", True, "34,759" in ukhsa["notes"])
    check("UKHSA applicants in notes", True, "104 applicants" in ukhsa["notes"])
    sn = [r for r in S["new_roles"] if r["role"].startswith("Publishing Assistant")][0]
    check("Springer Nature 85 applicants", True, "85 applicants" in sn["notes"])

# Board and SEEK counts
if os.path.exists("work/board/roles.json"):
    check("board roles", 1313, len(json.load(open("work/board/roles.json"))["roles"]))
for site, n in [("AU", 204), ("NZ", 36)]:
    p = f"work/seek-{site}.txt"
    if os.path.exists(p):
        check(f"SEEK {site} listings", n, sum(1 for l in open(p) if l.strip() and not l.startswith("#")))

print("ALL OK" if ok else "SOME CHECKS DIFFER")
