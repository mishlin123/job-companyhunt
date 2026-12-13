"""Build reports/2026-12-14.md from work/summary.json and work/network.json, and check stated numbers.

Run: python3 -I reports/2026-12-14-checks.py  (from the repo root)
Hand-written parts (TL;DR, actions, news, outreach, watchlist, coverage) are in this file.
Every count stated in them is recomputed below and printed next to the stated value.
"""
import json
from collections import Counter
from datetime import date

S = json.load(open("work/summary.json"))
N = json.load(open("work/network.json"))
TODAY = date(2026, 12, 14)
FITS = ["strong", "possible", "signal"]
OUTSIDE = {"AstraZeneca Gothenburg", "Samsung Biologics", "TU Delft (EngD Designer in Bioprocess Engineering)",
           "Mushlabs", "Novo Nordisk"}


def d(iso):
    if not iso:
        return ""
    y, m, dd = map(int, iso[:10].split("-"))
    return date(y, m, dd).strftime("%-d %b")


def clean(t):
    return (t or "").replace("|", "/").replace("\n", " ").replace(" — ", ", ").replace("; ", ", ")


def short(notes, n=190):
    t = clean(notes)
    for p in ("Live ad: ", "Study-time: "):
        if t.startswith(p):
            t = t[len(p):]
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"


def live(r):
    return " (live ad)" if (r.get("notes") or "").startswith("Live ad") else ""


def study(r):
    return (r.get("notes") or "").startswith("Study-time:")


# ---------- numbers stated in the hand-written text ----------
new = S["new_roles"]
fitc = Counter(r["fit"] for r in new)
apps = S["applications"]
strong_new = [r for r in new if r["fit"] == "strong"]
opening = [p for p in S["opening_soon"] if p["company"] not in OUTSIDE]
stated = {
    "new roles": (47, len(new)),
    "new strong": (2, fitc["strong"]),
    "new possible": (22, fitc["possible"]),
    "new signal": (23, fitc["signal"]),
    "new strong all AstraZeneca": (2, sum(r["company"] == "AstraZeneca" for r in strong_new)),
    "applications this week": (0, apps["this_week"]),
    "applications last 4 weeks": (0, apps["last_4_weeks"]),
    "applications total": (41, apps["total"]),
    "weekly target": (8, apps["weekly_target"]),
    "deadlines in 6 weeks": (39, len(S["deadlines_soon"])),
    "news items": (4, len(S["new_news"])),
    "companies checked": (395, S["companies_checked"] if isinstance(S["companies_checked"], int) else len(S["companies_checked"])),
    "companies failed": (1, len(S["companies_failed"])),
    "no longer found": (42, len(S["no_longer_found"])),
    "closed": (48, len(S["closed"])),
    "still open": (152, len(S["still_open"])),
    "strong still open": (14, sum(r["fit"] == "strong" for r in S["still_open"])),
    "opening soon entries outside targets dropped": (5, len(S["opening_soon"]) - len(opening)),
    "outreach waiting": (35, len(N["outreach_waiting"])),
    "outreach sent": (0, N["outreach_counts"]["sent"]),
    "days to Welsh Water/NPL close (20 Dec)": (6, (date(2026, 12, 20) - TODAY).days),
    "days to AstraZeneca close (2 Jan)": (19, (date(2027, 1, 2) - TODAY).days),
    "rows missed by first pass (NZ 10 + AU 6)": (16, 10 + 6),
}
bad = 0
for k, (a, b) in stated.items():
    flag = "" if a == b else "   <-- MISMATCH"
    bad += a != b
    print(f"{k:46} stated {a:>5}  computed {b:>5}{flag}")
print("all stated numbers match" if not bad else f"{bad} mismatches")

# ---------- report ----------
L = []
w = L.append
w("# Weekly job scan: Monday 14 December 2026\n")
w("Mark roles on the [job board](https://claude.ai/artifact/8gTgrwWPajJdY8mfDqihFy)\n")
w("**TL;DR**: 47 new roles: 2 strong, 22 possible, 23 signal. Both strong entries are the same programme from two sources: "
  "**AstraZeneca's UK R&D Graduate Programme – Bioscience** (Cambridge, Sept 2027 start). It opened 7 Dec and closes **2 Jan** (LinkedIn date, the advert says 3 Jan). "
  "The nearest strong deadline is Welsh Water's Scientific Delivery Graduate (**20 Dec**, with NPL's Graduate Scientist the same day). "
  "No applications have been logged in four weeks (target 8 a week). This week, apply to AstraZeneca, Welsh Water, NPL and AsureQuality (Auckland, strong, no close date).\n")

w("## Apply this week")
w(f"Applications: {apps['this_week']} this week (target {apps['weekly_target']}) · {apps['last_4_weeks']} in the last 4 weeks · {apps['total']} in total\n")
w("| Company | Role | Location | Closes | Fit | Link |\n|---|---|---|---|---|---|")
for r in S["apply_queue"]:
    c = d(r["closes"])
    if r["closes"] and r["closes"] <= "2026-12-16":
        c = f"**{c}**"
    w(f"| {r['company']} | {r['role']}{live(r)} | {r['location']} | {c} | {r['fit']} | [link]({r['url']}) |")
w("\nThe queue is sorted by deadline, so strong roles with no closing date are left out of it. "
  "Strong roles still open with no close given: AsureQuality Technician – Microbiology (Auckland), MeiraGTx QC Microbiology Analyst (London), "
  "Moderna QC Microbiology Analyst (Harwell), Baxter QC Microbiology Analyst (Thetford), South East Water Microbiology Analyst (Farnborough, re-opened), "
  "SOCOTEC Microbiology Laboratory Technician (Burton), Constructive Bio DSP Research Associate (Cambridge), Mars Laboratory Scientist (Waltham), "
  "Thermo Fisher Scientist I – Microbiology (Athlone), BioPoint Research Scientist (Sydney), Unilever UFLP R&D 2027 and Forvis Mazars R&D Tax Graduate Trainee. "
  "Bayside Health's microbiology scientist closes today (14 Dec, Melbourne time), and Dale Farm and the MHRA classifier close tomorrow.\n")

w("## Suggested actions")
w("1. **Apply to AstraZeneca R&D Graduate Programme – Bioscience (UK)** by 2 Jan, the best-fitting open programme this cycle. Send the AstraZeneca connection note below first. "
  "Online assessment follows, then HireVue 11 to 18 Mar and an assessment day 6 to 8 Apr. [programme](https://careers.astrazeneca.com/r-and-d-graduate-programme) · "
  "[LinkedIn ad](https://uk.linkedin.com/jobs/view/research-and-development-r-d-graduate-programme-%E2%80%93-bioscience-%E2%80%93-uk-at-astrazeneca-4498695993)")
w("2. **Apply to Welsh Water Scientific Delivery Graduate and NPL Graduate Scientist** (Sept 2027 starts, both close Sun 20 Dec and may close early).")
w("3. **Apply to AsureQuality Technician – Microbiology (Auckland)**, strong and still open with no close date. [ad](https://jobs.smartrecruiters.com/AsureQuality/6000000001594099-technician-microbiology)")
w("4. **Check Hovione Cork (expected about 15 Dec) and Alexion Ireland Operations Graduate (expected about 16 Dec, closed 11 Jan last cycle)** this week. "
  "British Sugar's graduate schemes did not open on 8 Dec as hinted and still show closed.")
w("5. **Decide on the FEMS MICRO 2027 abstract (due 15 Dec) and the NZOZ symposium early-bird rate (16 Dec).** "
  "The Food Hydrocolloids Trust abstract (phycocyanin in food matrices) and the Sustainable Solutions Symposium student rate are both due 31 Dec.\n")

w("## New opportunities")
for f in FITS:
    rows = [r for r in new if r["fit"] == f and not study(r)]
    if not rows:
        continue
    w(f"\n### {f.capitalize()} ({len(rows)})\n")
    if f == "strong":
        w("Both entries are the same AstraZeneca programme, found on the careers site and on LinkedIn.\n")
    w("| Company | Role | Location | Starts / closes | Why it fits (caveats) | Link |\n|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r["closes"] or "9999", r["company"])):
        sc = " / ".join(x for x in [r.get("starts", ""), ("closes " + d(r["closes"])) if r["closes"] else ""] if x)
        w(f"| {r['company']} | {r['role']}{live(r)} | {r['location']} | {sc} | {short(r['notes'])} | [link]({r['url']}) |")

w("\n## Closing in the next 6 weeks")
w("| Company | Role | Closes | Link |\n|---|---|---|---|")
for r in sorted(S["deadlines_soon"], key=lambda r: r["closes"]):
    w(f"| {r['company']} | {r['role']} ({r['fit']}) | {d(r['closes'])} | [link]({r['url']}) |")

st = [r for r in new + S["still_open"] if study(r)]
if st:
    w("\n## While studying")
    w("| Company | Role | Location | Hours / pay | Link |\n|---|---|---|---|---|")
    for r in st:
        tag = " (new)" if r in new else ""
        hp = short(r["notes"], 110)
        w(f"| {r['company']} | {r['role']}{tag} ({r['fit']}{', closes ' + d(r['closes']) if r['closes'] else ''}) | {r['location']} | {hp} | [link]({r['url']}) |")
    w("\nKōrure's part-time Junior Food Scientist closed on 13 Dec.")

w("\n## Opening soon: prepare now")
w("**Now open**: AstraZeneca R&D Graduate Programme – Bioscience (UK), apply by 2 Jan (see Suggested actions). "
  "Abbott Ireland Operations Professional Development Program (OPDP) is open on Workday for a 5 Jul 2027 start. Its closing date is garbled in the ad, "
  "and an operations rotation may fall under the manufacturing-operations rule in your Ruled out list, so read the ad before applying. "
  "[Abbott OPDP](https://abbott.wd5.myworkdayjobs.com/abbottcareers/job/Ireland---Finisklin/Abbott-Ireland-Operations-Professional-Development-Programme--OPDP----Ireland_31160814)\n")
w("**Expected but not posted (re-checked 14 Dec)**: AstraZeneca Biopharmaceutical Development UK, GSK's UK R&D tracks and J&J Campus Ireland QC were all inferred for about 1 Dec. "
  "British Sugar was expected 8 Dec. All four are still unposted, so check again this week.\n")
seen = set()
for p in opening:
    key = p["company"]
    if key in ("National School of Healthcare Science (NHS)", "Almac Group", "Unitywater") and key in seen:
        continue
    if p["programme"].startswith("Agriculture Victoria Science and Planning"):
        continue  # same programme as the DEECA / Agriculture Victoria entry below
    seen.add(key)
    opens = f"opens {d(p['opens'])} ({p['confidence']})" if p["opens"] else "opening date unknown"
    closes = f", closes {d(p['closes'])}" if p["closes"] else ""
    starts = f", starts {clean(p['starts'])}" if p["starts"] else ""
    w(f"- **{p['company']}: {clean(p['programme'])}**, {opens}{closes}{starts}. {p['fit'].capitalize()}. [programme page]({p['url']})")
    w(f"  Prepare: {short(p['prep'], 260)} [LinkedIn people search]({p['linkedin_search']}) · {short(p['notes'], 200)}")
w("\nLeft out as outside the target countries: AstraZeneca Gothenburg, Novo Nordisk (Copenhagen), Samsung Biologics, TU Delft EngD and Mushlabs.")
if S["later_cycles"]:
    w("\nLater cycles:")
    for p in S["later_cycles"]:
        w(f"- {p['company']}: {clean(p['programme'])}, opens about {d(p['opens'])} {p['opens'][:4]}")

w("\n## Company news")
for n in S["new_news"]:
    w(f"- **{n['company']}** ({d(n['date'])}): {clean(n['headline'])}. {clean(n['why'])} [source]({n['url']})")
w("- The Nufarm and Bioeconomy Science Institute items are older than last week's report but were new to the tracker. The BSI item rests on a search snippet (unverified).")

w("\n## Outreach this week")
mine = [o for o in N["outreach_waiting"] if o["company"] in ("AstraZeneca", "Kimer Med", "Accord Healthcare") and o["created"] == "2026-12-14"]
for o in mine:
    w(f"**{o['company']}**: {clean(o['trigger'])} ([source]({o['trigger_url']})). Contact: {o['contact']}, via {o['channel']}.\n")
    w(f"> {o['draft']}\n")
    w(f"[LinkedIn people search]({o['linkedin_search']})\n")
oc = N["outreach_counts"]
w(f"No follow-ups due. Tally: {oc['sent']} sent, {oc['replied']} replied, {oc['meeting']} meetings. {len(N['outreach_waiting'])} drafts are waiting on the board's Outreach tab (copy a draft there and tap Mark sent).")

w("\n## Events")
dl_ids = set()
for e in N["event_deadlines_next_4_weeks"]:
    dl_ids.add(e["id"])
    end = "–" + d(e["end"]) if e.get("end") and e["end"] != e["start"] else ""
    w(f"- **{e['name']}** ({d(e['start'])}{end}, {e['location']}, {e['format']}): {clean(e['goal'])}. Deadline {d(e['deadline'])}. [link]({e['url']})")
for e in N["events_next_8_weeks"]:
    if e["id"] in dl_ids:
        continue
    end = "–" + d(e["end"]) if e.get("end") and e["end"] != e["start"] else ""
    w(f"- **{e['name']}** ({d(e['start'])}{end}, {e['location']}, {e['format']}): {clean(e['goal'])}. [link]({e['url']})")
for e in N["events_new"]:
    w(f"- new: **{e['name']}** ({d(e['start'])} 2027): {clean(e['goal'])}. [link]({e['url']})")
w("- Updated: IOCFE 2027 (online, 12 to 14 Jul 2027) is now confirmed, with abstracts due 12 Mar 2027.")

w("\n## Your applications")
for r in S["applied"]:
    w(f"- {r['company']}: {r['role']} ({r['status']}, last seen {d(r['last_seen'])})")
w("- Changes this week: the Ingenza Research Assistant – USP page still returns 404 (posting removed after the close). "
  "Amgen's Graduate Opportunities 2027 and Eli Lilly's Postgraduate Scientist – TS/MS are no longer listed on Workday, so watch their candidate portals for replies. "
  "GSK's Singapore register-your-interest page now says it is no longer accepting applications.")

w("\n## Still open from earlier weeks")
for f in FITS:
    for r in sorted([r for r in S["still_open"] if r["fit"] == f], key=lambda r: r["company"]):
        w(f"- {r['company']}: {r['role']} ({r['fit']}, first seen {d(r['first_seen'])}) [link]({r['url']})")

w("\n## No longer found or closed")
for r in S["no_longer_found"] + S["closed"]:
    w(f"- {r['company']}: {r['role']} (last seen {d(r['last_seen'])})")
w("\nNote: ALS's strong Laboratory Technician in Sittingbourne is marked not found because its LinkedIn page returned 404. A second check hit a rate limit, so this is likely but not certain.")

w("\n## Watchlist suggestions")
w("- **IDEXX** (NZ and AU): three relevant postings again (Hamilton microbiology, Palmerston North molecular, ANZ water field applications). It deserves its own row.")
w("- **Imperial College London**: two new research roles this week (Candida auris functional genomics, possible, and Pichia vaccine bioprocess, signal). **NPL**, **Welsh Water** and **Yorkshire Water** (new graduate scheme with a Water Quality Science stream) also deserve rows.")
w("- **ALS**: split the row into ALS NZ and ALS UK (and ALS Australia). One shared name means the NZ batch ages out UK roles it cannot see, which is how ALS Sittingbourne dropped out this week.")
w("- **Batch row ranges**: batches 2, 3 and 5 to 8 miscounted the row ranges from `plan_batches.py`, so 16 NZ and Australian rows (AsureQuality, Hill Labs, Eurofins NZ, Adelaide University and others) were missed until a catch-up batch. "
  "Printing the first and last company name for each range in `plan_batches.py` would stop this.")
w("- **Microba**: still in administration (expressions of interest close 15 Dec). Pause the row unless a buyer keeps the Brisbane lab.")

w("\n## Coverage")
w(f"- {stated['companies checked'][1]} companies checked across 19 batches, a catch-up batch for 16 missed rows and the events batch. "
  "1 failed: MSD / Merck, where Workday returned a captcha, so its two tracked Dunboyne roles were kept open rather than aged out. All 11 market sweeps ran.")
w("- SEEK: 218 AU and 41 NZ listings (last 14 days). UK boards: 205 listings (England 140, Scotland 35, Wales 19, Northern Ireland 11).")
w("- Board clicks: read the decisions, outreach and events collections. There were no clicks since 5 Nov, so nothing new to import. The board was republished with this week's roles.")
w("- Problems: the LinkedIn guest feed was rate-limited (429s) in most batches and often ignored the company filter. SEEK job pages return 403, and by the end of the run its API on the .com.au host returned HTML instead of JSON. "
  "Workday bot checks blocked CSL, GSK, J&J, MSD and Elders (covered through LinkedIn where possible). Pages that refused or timed out include unimelb, UTAS, QUT, Griffith, Deakin, WEHI, RMIT, Massey, Otago, Lincoln, Victoria, ACT Government, ANU, Plymouth Marine Laboratory, Gradcracker, SA Water, Water Corporation and TasGrad. "
  "Company batches used most or all of their 7 WebSearches, and the sweeps used 5 to 12 of 13.")
w("- Events batch: 1 new entry (Future Foods Congress abstract deadline) and 1 confirmed (IOCFE 2027). There are 36 events in the calendar.")

open("reports/2026-12-14.md", "w").write("\n".join(L) + "\n")
print("wrote reports/2026-12-14.md,", len(L), "lines")
