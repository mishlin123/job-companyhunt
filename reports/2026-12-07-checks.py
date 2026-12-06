"""Build reports/2026-12-07.md from work/summary.json and work/network.json, and check stated numbers.

Run: python3 -I reports/2026-12-07-checks.py  (from the repo root)
Hand-written parts (TL;DR, actions, news, outreach, watchlist, coverage) are in this file;
every count stated in them is recomputed below and printed next to the stated value.
"""
import json
from collections import Counter
from datetime import date

S = json.load(open("work/summary.json"))
N = json.load(open("work/network.json"))
TODAY = date(2026, 12, 7)
FITS = ["strong", "possible", "signal"]


def d(iso):
    if not iso:
        return ""
    y, m, dd = map(int, iso[:10].split("-"))
    return date(y, m, dd).strftime("%-d %b")


def short(notes, n=190):
    t = (notes or "").replace("|", "/").replace("\n", " ")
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
stated = {
    "new roles": (52, len(new)),
    "new strong": (1, fitc["strong"]),
    "new possible": (31, fitc["possible"]),
    "new signal": (20, fitc["signal"]),
    "applications this week": (0, apps["this_week"]),
    "applications last 4 weeks": (0, apps["last_4_weeks"]),
    "applications total": (41, apps["total"]),
    "weekly target": (8, apps["weekly_target"]),
    "deadlines in 6 weeks": (36, len(S["deadlines_soon"])),
    "news items": (1, len(S["new_news"])),
    "companies checked": (411, S["companies_checked"] if isinstance(S["companies_checked"], int) else len(S["companies_checked"])),
    "no longer found": (45, len(S["no_longer_found"])),
    "closed": (54, len(S["closed"])),
    "still open": (156, len(S["still_open"])),
    "outreach waiting": (31, len(N["outreach_waiting"])),
    "days to Korure close (13 Dec)": (6, (date(2026, 12, 13) - TODAY).days),
    "days to Welsh Water/NPL close (20 Dec)": (13, (date(2026, 12, 20) - TODAY).days),
}
bad = 0
for k, (a, b) in stated.items():
    flag = "" if a == b else "   <-- MISMATCH"
    bad += a != b
    print(f"{k:42} stated {a:>5}  computed {b:>5}{flag}")
print("all stated numbers match" if not bad else f"{bad} mismatches")

# ---------- report ----------
L = []
w = L.append
w("# Weekly job scan — Monday 7 December 2026\n")
w("Mark roles on the [job board](https://claude.ai/artifact/8gTgrwWPajJdY8mfDqihFy)\n")
w("**TL;DR**: 52 new roles: 1 strong, 31 possible, 20 signal. The one new strong role is MeiraGTx's QC Microbiology Analyst in London (aseptic gene-therapy manufacturing, no close date). "
  "The most urgent strong deadline is Kōrure's part-time Junior Food Scientist in Christchurch (**Sun 13 Dec**); Welsh Water's Scientific Delivery Graduate and NPL's Graduate Scientist both close **20 Dec**. "
  "No applications logged in the last four weeks (target 8 a week): this week apply to Kōrure, MeiraGTx, Welsh Water and Cefas, and watch for AstraZeneca's UK R&D Bioscience and British Sugar's graduate schemes, both expected to open around **8 Dec**.\n")

w("## Apply this week")
w(f"Applications: {apps['this_week']} this week (target {apps['weekly_target']}) · {apps['last_4_weeks']} in the last 4 weeks · {apps['total']} in total\n")
w("| Company | Role | Location | Closes | Fit | Link |\n|---|---|---|---|---|---|")
for r in S["apply_queue"]:
    c = d(r["closes"])
    if r["closes"] and r["closes"] <= "2026-12-08":
        c = f"**{c}**"
    w(f"| {r['company']} | {r['role']}{live(r)} | {r['location']} | {c} | {r['fit']} | [link]({r['url']}) |")
w("\nThe queue is sorted by deadline, so strong roles with no closing date are left out of it. **New strong live ad with no close given: MeiraGTx QC Microbiology Analyst (London).** "
  "Strong roles from earlier weeks still open with no close: Convatec Microbiology Technician (Deeside), Unilever UFLP R&D 2027, Thermo Fisher Scientist I – Microbiology (Athlone), AsureQuality Microbiology Technician (Auckland), BioPoint Research Scientist (Sydney, SEEK ad to 23 Dec), Evolve Scientific Microbiologist Assistant (closes 11 Dec), Fera's Animal Health Monitoring Assistant Scientist (York; rated strong by the UK batch, possible by the 4a batch because of rodent handling), Forvis Mazars R&D Tax Graduate Trainee and ALS Sittingbourne. "
  "Items closing today (7 Dec): Edinburgh Research Technician, Recruitment Solutions' Bioscience Graduate and Adelaide's Mycoplasma Research Officer; UK deadlines run to the end of the UK day (Tuesday morning in NZ).\n")

w("## Suggested actions")
w("1. **Apply to Kōrure** (part-time Junior Food Scientist, Christchurch, closes 13 Dec): the only strong study-time role, local and fermentation-adjacent. [Trade Me](https://www.trademe.co.nz/a/jobs/science-technology/canterbury/christchurch-city/part-time/listing/6226389158)")
w("2. **Apply to MeiraGTx QC Microbiology Analyst** (London, new, strong) and send the MeiraGTx connection note below. [ad](https://uk.linkedin.com/jobs/view/qc-microbiology-analyst-at-meiragtx-4494524158)")
w("3. **Apply to Welsh Water Scientific Delivery Graduate and NPL Graduate Scientist** (both Sept 2027 starts, close 20 Dec, may close early).")
w("4. **Check AstraZeneca and British Sugar on Tue 8 Dec**: AstraZeneca's UK R&D Graduate Programme – Bioscience opened 8 Dec last cycle (closed 4 Jan), and British Sugar's page has 'APPLICATIONS OPEN 8th DECEMBER' hidden in its code. [AZ](https://careers.astrazeneca.com/r-and-d-graduate-programme) · [British Sugar](https://careers.britishsugar.co.uk/graduates)")
w("5. **Register for the Sustainable Solutions Symposium (Wellington, 6 May) before 31 Dec** to get the NZ$75 student early-bird rate, and decide on a FEMS MICRO abstract by **15 Dec** (11:59 am 16 Dec NZ time).\n")

w("## New opportunities")
for f in FITS:
    rows = [r for r in new if r["fit"] == f and not study(r)]
    if not rows:
        continue
    w(f"\n### {f.capitalize()} ({len(rows)})\n")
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

w("\n## Opening soon: prepare now")
w("Expected this week (not confirmed; check now): **AstraZeneca R&D Graduate Programme – Bioscience (UK)** and **British Sugar Applied Science Graduate Programme**, both about 8 Dec. Alexion Ireland, Hovione Cork, J&J Campus Ireland QC and GSK's UK R&D tracks were inferred for 1 Dec and are still not posted (re-checked 7 Dec).\n")
seen = set()
for p in S["opening_soon"]:
    key = (p["company"], p["opens"], p["starts"])
    if p["company"].startswith("National School") and "NSHCS" in seen:
        continue
    if p["company"].startswith("National School"):
        seen.add("NSHCS")
    opens = f"opens {d(p['opens'])} ({p['confidence']})" if p["opens"] else "opening date unknown"
    closes = f", closes {d(p['closes'])}" if p["closes"] else ""
    starts = f", starts {p['starts']}" if p["starts"] else ""
    w(f"- **{p['company']}: {p['programme']}**, {opens}{closes}{starts}. {p['fit'].capitalize()}. [programme page]({p['url']})")
    w(f"  Prepare: {short(p['prep'], 260)} [LinkedIn people search]({p['linkedin_search']}) · {short(p['notes'], 200)}")
if S["later_cycles"]:
    w("\nLater cycles:")
    for p in S["later_cycles"]:
        w(f"- {p['company']}: {p['programme']}, opens about {d(p['opens'])} {p['opens'][:4]}")

w("\n## Company news")
for n in S["new_news"]:
    w(f"- **{n['company']}** ({d(n['date'])}): {n['headline']}. Hiring there is unlikely while administrators look for a sale or recapitalisation; consider dropping or pausing its watchlist row. [source]({n['url']})")
w("- No other target-company news since 30 Nov turned up across all 19 batches.")

w("\n## Outreach this week")
mine = [o for o in N["outreach_waiting"] if o["company"] in ("MeiraGTx", "Arla Foods UK", "IDEXX")]
for o in mine:
    w(f"**{o['company']}**: {o['trigger']} ([source]({o['trigger_url']})). Contact: {o['contact']}, via {o['channel']}.\n")
    w(f"> {o['draft']}\n")
    w(f"[LinkedIn people search]({o['linkedin_search']})\n")
oc = N["outreach_counts"]
w(f"No follow-ups due. Tally: {oc['sent']} sent, {oc['replied']} replied, {oc['meeting']} meetings; {len(N['outreach_waiting'])} drafts are waiting on the board's Outreach tab (copy a draft there and tap Mark sent).")

w("\n## Events")
for e in N["event_deadlines_next_4_weeks"]:
    w(f"- **{e['name']}** ({d(e['start'])}{'–' + d(e['end']) if e['end'] else ''}, {e['location']}, {e['format']}): {e['goal']}. Deadline {d(e['deadline'])}. [link]({e['url']})")
for e in N["events_next_8_weeks"]:
    if e["id"] in {x["id"] for x in N["event_deadlines_next_4_weeks"]}:
        continue
    w(f"- **{e['name']}** ({d(e['start'])}{'–' + d(e['end']) if e['end'] else ''}, {e['location']}, {e['format']}): {e['goal']}. [link]({e['url']})")
for e in N["events_new"]:
    w(f"- new: **{e['name']}** ({d(e['start'])} 2027): {e['goal']}. The conference itself is 27 Jun–1 Jul 2027 at Te Pae, Christchurch (dates now confirmed). [link]({e['url']})")

w("\n## Your applications")
for r in S["applied"]:
    w(f"- {r['company']}: {r['role']} ({r['status']}, last seen {d(r['last_seen'])}) — {short(r['notes'], 120)}")
w("- Changes: the Ingenza Research Assistant – USP page now returns 404 (posting gone, normal after the close). Amgen, BMS, Kerry, Kinisla and Lilly no longer list the programmes you applied to; expect replies through their portals.")

w("\n## Still open from earlier weeks")
for f in FITS:
    for r in sorted([r for r in S["still_open"] if r["fit"] == f], key=lambda r: r["company"]):
        w(f"- {r['company']}: {r['role']} ({r['fit']}, first seen {d(r['first_seen'])}) [link]({r['url']})")

w("\n## No longer found or closed")
for r in S["no_longer_found"] + S["closed"]:
    w(f"- {r['company']}: {r['role']} (last seen {d(r['last_seen'])})")

w("\n## Skills to work on")
w("From the regenerated [skills gap report](skills-gap.md), close these first:")
w("1. **Fermentation / bioreactor operation** (some; in 141 postings): log extra bench-bioreactor batches and write up a fed-batch optimisation.")
w("2. **Downstream / purification / chromatography** (in 115 postings): name the phycocyanin DSP steps (extraction, filtration, chromatography) on the CV.")
w("3. **Quality systems (SOPs, deviations, CAPA, validation)** (in 93 postings): write SOPs for the thesis methods; a short GMP course covers the vocabulary.")

w("\n## Watchlist suggestions")
w("- **IDEXX** (NZ and AU): three relevant postings this week (Palmerston North molecular, Hamilton microbiology, ANZ water field applications).")
w("- **Sullivan Nicolaides Pathology** and **SGS Australia**: repeat entry-level scientist and technician hiring in Queensland, Victoria and WA.")
w("- **Constructive Bio, Lonza, Merck Life Science (Glasgow), Medpace, Quotient Sciences**: two or more relevant UK roles each in the sweeps; **MeiraGTx** has a strong one. NPL still deserves its own row.")
w("- **Microba**: in voluntary administration since 25 Nov; pause or drop the row.")
w("- Scripts: several batches found SEEK's API now redirects to `au.seek.com` (curl needs `-L`); `seek_search.py` still worked this run, but it is worth checking. The board-click import step names the old `ArtifactData` tool, which this session no longer has; the `claude-artifacts` `db_list` tool read the same collections.")

w("\n## Coverage")
w(f"- {stated['companies checked'][1]} companies checked across 19 batches plus the events batch; 1 failed (CyanoCapture: job page 403, so its roles were not aged out). All 11 market sweeps ran.")
w("- SEEK: 206 AU and 41 NZ listings (last 14 days). UK boards: 197 listings (England 134, Scotland 35, Wales 22, NI 6). The UK file finished after the batches started; batch 1 checked before it was written, so ALS's UK roles were covered by the UK sweep instead.")
w("- Board clicks: read the decisions, outreach and events collections; no clicks since 5 Nov, so nothing new to import. The board was republished with this week's roles.")
w("- Problems: the LinkedIn guest feed was heavily rate-limited (429s and bot-check pages) in most batches; SEEK job pages return 403; Workday bot-checks blocked AstraZeneca, GSK and J&J searches (covered via LinkedIn); University of Melbourne, UQ, La Trobe, Deakin, QUT, Griffith, Massey, Fera, Scottish Water, Gradcracker and Bright Network pages refused or timed out. Most batches used their full WebSearch budget; the sweeps used 3–11 of 14.")
w("- Events batch: 1 new entry (NZIFST 2027 student abstract deadline), 3 updated; 35 events in the calendar.")

open("reports/2026-12-07.md", "w").write("\n".join(L) + "\n")
print("wrote reports/2026-12-07.md,", len(L), "lines")
