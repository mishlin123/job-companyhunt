"""Checks the numbers stated in reports/2026-11-30.md against the run's files.
Run from the repo root: python3 -I reports/2026-11-30-checks.py"""
import json, glob, datetime, collections, os

S = json.load(open("work/summary.json"))
N = json.load(open("work/network.json"))
bad = 0


def check(label, stated, actual):
    global bad
    ok = stated == actual
    bad += not ok
    print(f"{'OK ' if ok else 'BAD'} {label}: stated {stated!r}, computed {actual!r}")


fits = collections.Counter(r["fit"] for r in S["new_roles"])
check("new roles", 40, len(S["new_roles"]))
check("new strong", 4, fits["strong"])
check("new possible", 21, fits["possible"])
check("new signal", 15, fits["signal"])
a = S["applications"]
check("applications this week", 0, a["this_week"])
check("applications last 4 weeks", 1, a["last_4_weeks"])
check("applications total", 41, a["total"])
check("weekly target", 8, a["weekly_target"])
check("companies checked", 412, len(S["companies_checked"]) if isinstance(S["companies_checked"], list) else S["companies_checked"])
check("roles reported by batches", 266, sum(len(json.load(open(f))["roles"]) for f in glob.glob("work/findings-*.json")))
check("findings files", 19, len(glob.glob("work/findings-*.json")))
check("deadlines in next 6 weeks", 41, len(S["deadlines_soon"]))
check("queue roles closing today", 3, sum(r["closes"] == "2026-11-30" for r in S["apply_queue"]))
check("strong still open", 24, sum(r["fit"] == "strong" for r in S["still_open"]))

# weekdays and deadlines named in the text
check("4 Dec 2026 is a Friday", "Friday", datetime.date(2026, 12, 4).strftime("%A"))
check("30 Nov 2026 is a Monday", "Monday", datetime.date(2026, 11, 30).strftime("%A"))
closes = {r["company"]: r["closes"] for r in S["still_open"] + S["new_roles"]}
check("Moredun closes", "2026-12-04", closes["Moredun Research Institute"])
check("Welsh Water closes", "2026-12-20", closes["Dŵr Cymru Welsh Water"])
check("NPL closes", "2026-12-20", closes["National Physical Laboratory (NPL)"])
check("Cefas closes", "2027-01-04", closes["Cefas"])
ev = {e["name"]: e for e in N["event_deadlines_next_4_weeks"] + N["events_next_8_weeks"] + N["events_new"]}
check("BPS register by", "2026-12-01", ev["British Phycological Society Annual Meeting (BPS 2027)"]["register_by"])
check("FEMS abstracts", "2026-12-15", ev["FEMS MICRO 2027 - abstract deadline"]["abstract_deadline"])
check("new events", 1, len(N["events_new"]))
check("new outreach drafts", 3, sum(o["created"] == "2026-11-30" for o in N["outreach_waiting"]))
for o in N["outreach_waiting"]:
    if o["created"] == "2026-11-30" and "LinkedIn" in o["channel"]:
        check(f"{o['company']} note under 300 chars", True, len(o["draft"]) < 300)

# board files
def header_counts(path):
    return open(path).readline().strip()
check("SEEK AU header", "# SEEK AU: 242 matching of 2850 listings in the last 14 days", header_counts("work/seek-AU.txt"))
check("SEEK NZ header", "# SEEK NZ: 44 matching of 1524 listings in the last 14 days", header_counts("work/seek-NZ.txt"))
check("UK header", "# UK: 209 matching of 1248 listings (Reed and LinkedIn: last 14 days; NHS boards: newest) · England 134, Scotland 38, Wales 17, Northern Ireland 20", header_counts("work/uk-jobs.txt"))
check("board decisions imported", 96, len(os.listdir("work/board-clicks/decisions")))

# search budget (per-batch counts as reported by each agent)
used = {1: 7, 2: 7, 3: 7, 4: 7, 5: 6, 6: 7, 7: 7, 8: 7, 9: 7, 10: 6, 11: 6, 12: 7, 13: 4,
        14: 3, 15: 4, 16: 6, 17: 9, 18: 7, 19: 11, "events": 8}
budget = {**{i: 7 for i in range(1, 13)}, 13: 4, **{i: 14 for i in range(14, 20)}, "events": 8}
check("searches used", 133, sum(used.values()))
check("searches budgeted", 180, sum(budget.values()))

# durations (ms reported by the agents) and the UK scrape (started 07:30, file written 07:46)
check("batch 18 minutes", 73, round(4392933 / 60000))
check("longest other batch under 20 min", True, max(1157489, 1082934, 741094, 700459) / 60000 < 20)
check("UK scrape minutes", 16, 46 - 30)
# BLIS figures quoted from the NZX announcement via batch 2
blis = [n for n in json.load(open("work/findings-2.json"))["news"] if n["company"] == "BLIS Technologies"][0]
check("BLIS headline has $8.9m and 16%", True, "$8.9m" in blis["headline"] and "16%" in blis["headline"])

print("\nALL OK" if not bad else f"\n{bad} CHECK(S) FAILED")
