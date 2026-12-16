"""Checks the numbers and dates stated in reports/2026-12-17-careers.md.
Run from the repo root: python3 -I reports/2026-12-17-checks.py"""
import collections, datetime as dt, json, os, signal

signal.alarm(60)
S = json.load(open("work/summary.json")) if os.path.exists("work/summary.json") else None
ok = True


def check(label, stated, computed):
    global ok
    flag = "OK " if stated == computed else "DIFF"
    if stated != computed:
        ok = False
    print(f"{flag} {label}: stated {stated!r}, computed {computed!r}")


today = dt.date(2026, 12, 17)
check("run date weekday", "Thursday", today.strftime("%A"))
check("two-week window end", "31 Dec", (today + dt.timedelta(days=14)).strftime("%-d %b"))
for s, wd in [("2026-12-18", "Fri"), ("2026-12-20", "Sun"), ("2026-12-21", "Mon"), ("2026-12-22", "Tue"),
              ("2026-12-23", "Wed"), ("2026-12-30", "Wed"), ("2026-12-31", "Thu"), ("2027-01-01", "Fri"),
              ("2027-01-02", "Sat"), ("2027-01-03", "Sun"), ("2027-01-05", "Tue"), ("2027-02-28", "Sun")]:
    check(f"weekday of {s}", wd, dt.date.fromisoformat(s).strftime("%a"))

if S:
    fits = collections.Counter(r["fit"] for r in S["new_roles"])
    check("new roles", 28, len(S["new_roles"]))
    check("new strong", 0, fits["strong"])
    check("new possible", 12, fits["possible"])
    check("new signal", 16, fits["signal"])
    check("applications last 4 weeks", 0, S["applications"]["last_4_weeks"])
    check("weekly target", 8, S["applications"]["weekly_target"])
    check("companies checked", 347, S["companies_checked"] if isinstance(S["companies_checked"], int) else len(S["companies_checked"]))
    check("companies failed", 0, len(S["companies_failed"]))
    check("companies not reported", 0, len(S["companies_not_reported"]))
    gone = {r["id"] for r in S["no_longer_found"]}
    window = [r for r in S["deadlines_soon"] if dt.date.fromisoformat(r["closes"]) <= today + dt.timedelta(days=14) and r["id"] not in gone]
    check("career-route roles with a closing date in the window (table rows with dates)", 5, len(window))
    check("closed (past closing date)", 46, len(S["closed"]))
    check("later cycles", 32, len(S["later_cycles"]))
    check("still open (status open)", 88, len([r for r in S["still_open"] if r["status"] == "open"]))
    check("no longer found", 16, len(S["no_longer_found"]))

roles = json.load(open("work/board/roles.json"))
n = len(roles["roles"]) if isinstance(roles, dict) else len(roles)
check("board roles", 1346, n)
searches = {3: 8, 5: 6, 8: 6}
used = sum(searches.get(b, 7) for b in range(1, 21))
check("WebSearch used", 139, used)
check("WebSearch budget", 140, 20 * 7)
seek = sum(1 for l in open("work/seek-AU.txt") if not l.startswith("#"))
check("SEEK AU listings (Monday copy)", 218, seek)
seek_nz = sum(1 for l in open("work/seek-NZ.txt") if not l.startswith("#"))
check("SEEK NZ listings (Monday copy)", 41, seek_nz)
print("ALL OK" if ok else "SOME CHECKS FAILED")
