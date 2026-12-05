# Independent check 2: WP1 task 2 link sweep (6 Dec 2026)

Checker: a separate Claude agent that didn't build the sweep. Nothing in the repo was changed.
Baseline: repo branch content-pedagogy-review @ 2bf1997; Garden data `/tmp/gx_main.js` (main 0218cf2).
Files checked: `inventory/LINK-SWEEP.md`, `link-sweep-2026-12.csv`, `missing-scores-2026-12.csv`, `sweep/yt.json`, `sweep/imslp.json`, `sweep/links.js`, `sweep/miss.js`, REGISTER.md (CP-0010, CP-0060 to CP-0064, v2.3 header and change log), pilot-report.md §8, LOG.md (last 3 rows), WP1.md tasks 2 and 3.
My scratch scripts are in `/home/claude/sweep/` (comp.js, gx.json).

---

## 1. Completeness: PASS

- From `/tmp/gx_main.js` (`ATLAS.full[lantern].media[i]`): **1,360** non-empty recording URLs and **845** non-empty score URLs.
- CSV: 2,205 data rows, 1,360 `rec` and 845 `score`.
- A multiset compare on (id, link type, URL), exact string match: **0 missing, 0 extra, 0 duplicates**.
- `yt.json` has 1,336 unique ids, the same set as the 1,336 YouTube rows in the CSV. `imslp.json` has 805 unique ids, the same set as the 805 IMSLP rows.
- The raw JSON agrees with the CSV on every row: every YouTube title (status 200) and every IMSLP final page title appears in the CSV's metadata cell, and every IMSLP redirect flag matches a "via redirect" note. 0 mismatches.

## 2. Counts: PASS, with three exceptions

**These match:**

| Figure | Recomputed | Source |
|---|---|---|
| YouTube recordings 1,336; resolves 1,336 | 1,336 (1,328 oEmbed 200 + 8 oEmbed 401) | yt.json, CSV |
| Other-host recordings 24 = AMC 7, Bandcamp 13, Presto 1, megumimasaki 1, ANU 1, aso.gov.au 1 | 24 | CSV host |
| Other hosts: resolves 23, restricted 6, fails 1 | 23 / 6 / 1 | CSV |
| Other hosts: metadata retrieved 17 | 17 rows with category "Metadata retrieved" | CSV |
| IMSLP 805; 41 via a redirect | 805; 41 | imslp.json `[2]`, CSV note |
| AMC scores 39 (37 + 2 on representation.australianmusiccentre.com.au), all Restricted | 39 | CSV |
| CPDL 1, Unverified | 1 | CSV |
| All: 2,205; resolves 2,203 (1 "unknown", 1 "NO") | 2,203 | CSV `resolves` |
| Restricted 45 = 6 + 39 | 45 | CSV |
| 8 embedding-off ids (viol#4, quintet#5, concertmass#1, medmass#3, medmass#4, polychoral#1, frottola#3, globalfusion#2) | Exactly these 8 are the only non-200 results (all 401) | yt.json |
| 46 AMC links = 7 recordings + 39 scores | 46 | CSV host |
| 604 missing scores: 176 / 121 / 231 / 47 / 29 | Same, from the CSV and from re-running `sweep/miss.js` on /tmp/gx_main.js; same id set | missing-scores CSV |
| 24 IMSLP candidates, all in the pre-1900 class | 24 | missing-scores CSV |
| CP-0064: 47 + 29 = 76 not applicable; 176 + 121 + 231 + 76 = 604 | Yes | |

**Exceptions:**

- **(a) The "Metadata retrieved" total of 2,197 mixes two definitions.** 2,197 = 1,336 + 17 + 805 + 39. The 39 AMC scores are counted although their category is "Restricted". The 6 store-page recordings are left out, although their metadata (product titles) was retrieved and recorded. Counting rows by category gives 2,158. Counting rows where metadata was obtained gives 2,203 (or 2,195 without the 8 watch-page cases). 2,197 matches neither. The column needs one definition.
- **(b) The 8 embedding-off rows are counted as "Metadata retrieved", but no metadata was kept.** Their CSV cell reads "(see watch page)". yt.json has empty title and author for them. No raw watch-page result (`playabilityStatus`, `playableInEmbed`) is saved anywhere in `sweep/`.
- **(c) I couldn't reproduce 218, 34 or 24.** These are the YouTube titles that don't name the composer, the titles sharing no word with the Garden's title, and the IMSLP pages crediting a different name. No script and no list of flagged ids was saved. My own reasonable heuristics over the same raw JSON give:
  - composer not named: 212–257 (127 of the 257 on "- Topic" channels)
  - no shared title word: 42
  - IMSLP credits a different name: 16–48

  So the published figures are plausible but can't be audited. My IMSLP list also contains cases that aren't simple spelling, collection or manuscript variants, e.g. balletcour#0–2 (IMSLP: Beaujoyeulx; card: Salmon, Beaulieu and others) and cantiga#1–3 (IMSLP: "Ivrea, Alfonso X de"). The report's "All are spelling variants, collections or manuscripts, or deliberate links" can't be checked without the list.

## 3. Category logic: PASS on the CSV; FAIL on one report claim

- CSV categories used: Metadata retrieved (2,158), Restricted (AMC sale or hire) (39), Restricted (store page) (6), Unverified (bot check) (1), FAILS (link broken) (1). **No row claims Playback available, Identity verified or Musical content verified.**
- Every non-200 YouTube result (8, all 401) carries a reason in its note: "oEmbed 401: embedding disabled; watch page playability OK". None is passed silently. As in 2(b), though, the "Metadata retrieved" claim for these 8 has no stored metadata behind it.
- **FAIL: the report claims more than the rule allows.** LINK-SWEEP.md says the sweep reached "Playback available" in eight cases, because the watch page reported playability OK. That breaks the stated rule (a machine check claims at most "Metadata retrieved"). It also misreads WP1's own definition ("Playback was actually established in the tested environment"): a playability flag read from page JSON is metadata, not established playback. And it contradicts pilot-report §8, which says "The machine sweep tops out at 'Metadata retrieved'". Separately, WP1.md line 46 says the sweep "can reach 'Playback available' at most", which conflicts with the rule given for this check. One of them should be reconciled.
- **Restricted (AMC sale or hire) is applied to atsicomposers#3, which is an artist profile, not a work page.** The CSV's own cell says "AMC artist profile (no work page)". Nothing on a profile page shows sale or hire terms.
- **concertonow#3's CSV row says "AMC page (title matches work)" with no flag**, while the report and CP-0062 say it is the wrong version. The AMC metadata cells for the 39 scores record a judgement ("title matches work") rather than the title retrieved, and there is no raw AMC or Bandcamp results file. Those 61 non-YouTube, non-IMSLP rows rest only on the CSV text.
- **"FAILS (link broken)" isn't one of WP1's seven categories**, yet pilot §8 says "The seven verification categories worked as written". A defect outcome needs adding to the schema, or the wording needs to change.
- IMSLP redirects worth stating: several land on a page with a different title. One of them shows the identity risk:
  - postromsong#5 (core): "Songs to the Dark Virgin" redirects to "4 Songs from The Weary Blues". I confirmed by WebFetch that the song is No. 2 on that page, so it's fine.
  - etude#0: Op.50 redirects to "84 Etudes, Opp.30 & 40"; the card note says the complete 84 studies.
  - sprechstimme#4 (core): redirects to "Gesprochene Musik".
  - symconc#0: redirects to "Sinfonia concertante No.28".

  The report lists only composer-name differences for IMSLP, not title changes on redirect. This is a should, not a defect.

## 4. Register rows CP-0060 to CP-0064: PASS on ids, counts and types; wording issues

- **ids and counts are consistent with the CSV and the report:**
  - CP-0060 atsistage#6 is the only FAILS row.
  - CP-0061 frottola#4 is the only CPDL and Unverified row.
  - CP-0062 concertonow#3.
  - CP-0063 has the 6 store pages. lauda#4 is Presto; postromsong#6, ausmodern#0, artjazz#1, serialism#6 and thirdstream#6 are AMC product pages. These exactly match the CSV's "Restricted (store page)" rows.
  - CP-0064's 176 / 24 / 121 / 231 / 76 all match.
  - The CP-0010 update ("2,203 of 2,205 resolve") matches.
- **Strength of wording:**
  - **CP-0060 "the clip is gone" goes further than the evidence.** The evidence is that this URL redirects to an NFSA page about the retired site. That shows the clip is no longer at this address, not that it no longer exists; NFSA may hold it elsewhere. LINK-SWEEP.md's "The clip is no longer there" is fine. I couldn't re-test this one: WebFetch returned a stored copy of unknown date showing the old ASO page with the clip, which neither confirms nor refutes the live redirect, and the sandbox proxy refuses aso.gov.au.
  - **CP-0062 is stated soundly.** It's typed "Unverified (likely Defect)". My WebFetch of the AMC page confirms the title "Oboe concerto : bird spirit dreaming : oboe with piano", with instrumentation "Oboe, piano (reduction of orchestral parts)". Note that the Garden URL's slug reads "concerto-for-oboe-and-orchestra", and the page's audio sample is the chamber-orchestra version, which may explain how the link was chosen.
  - **CP-0010's next-action text says "Each missing score is classed as missing, not applicable, restricted or unpublished"** without the word "provisional". CP-0064 and the report correctly say the classes are provisional, and that "unpublished" isn't used. That's a minor overstatement.
  - **The REGISTER header reads "(v2.3, approved)".** v2.3 adds five rows that Justin hasn't approved as register content, so the "approved" label should be checked.
- WP1 task 2 says "register rows only for failures". CP-0064 isn't a failure, but it's a reasonable inventory row. No action needed.

## 5. Re-test sample (WebFetch)

| Link | Result | Matches CSV? |
|---|---|---|
| opera#0 rec, oEmbed for 4HTgm-vTIIc | "Jacopo Peri, L'Euridice, Prologue (1600)", jwhill7 | Yes |
| pwsym#6 rec, oEmbed for l9MbXTmAunY | "Galina Ustvolskaya - Symphony No 2 (Salzburg, 2018)", channel391 | Yes (title) |
| viol#4 rec, oEmbed for M6VIdf_0-A0 (embedding off) | Failed at the site with a client error, nothing returned (WebFetch doesn't show the code) | Consistent with 401. I can't check the watch-page playability claim |
| opera#0 score, imslp.org/wiki/Euridice_(Peri,_Jacopo) | "Euridice (Peri, Jacopo)", work page with 9 vocal scores. This was WebFetch's stored copy from 1 Dec 2026, not live | Yes |
| nationaldance#1 score, Bamboula, Op.2 (Gottschalk) | Work page, 6 scores | Yes |
| postromsong#5 score (redirect case) | Redirects to "4 Songs from The Weary Blues (Price, Florence)", which contains "2. Songs to the Dark Virgin" | Yes |
| concertonow#3 score (AMC) | The oboe-with-piano version | Supports CP-0062 |
| atsistage#6 rec (aso.gov.au) | Stored copy of unknown date shows the old ASO clip page. The proxy refuses live access | Inconclusive |

No tool refused a site. The bash sandbox's proxy refuses youtube.com and aso.gov.au, and I didn't try to get around it.

## 6. Wording: PASS

- **Australian spelling:** no US spellings found in the new text (LINK-SWEEP.md, CP-0010, CP-0060–0064, pilot §8, LOG rows, WP1 rows), checked by pattern search for -ize, -yze, color, center, catalog, license, program and similar.
- **No claim that the Garden was changed.** LINK-SWEEP.md says "Nothing in either app was changed". Commit 2bf1997 touches only `dev/tests/reports/spec-content-pedagogy/**` and REVIEWS.md, with no app files.
- **Minor:**
  - Pilot §8 says "45 restricted, as expected for Australian works in copyright", but lauda#4 (Presto, a Renaissance lauda) isn't an Australian work.
  - WP1 task 2 says "Empty notes and missing performer credits are recorded separately". The sweep doesn't record performer credits (task 1 counted only empty notes), yet task 2 is marked Done, and the report's "Not done" section doesn't mention it.
  - The spot-check draw (seed 20261206) can't be reproduced because no script was saved.

---

## Overall: NOT READY

The links data is sound: 2,205 rows, complete and exact, and every number in the results table except the "Metadata retrieved" total reconciles. Three fixes are needed before the report can stand as evidence. All of them are text or file additions; the sweep doesn't need re-running.

**Must**
1. Remove or requalify the "Playback available (in eight cases)" claim in LINK-SWEEP.md. The playability flag is metadata, and the claim contradicts pilot §8 and the stated rule. Reconcile WP1.md line 46 ("can reach Playback available at most") with that rule.
2. Give the "Metadata retrieved" column in the results table one definition, and recount it. 2,197 currently counts the 39 Restricted AMC scores but not the 6 store pages, and includes the 8 watch-page rows that have no stored metadata.
3. Save the evidence behind the identity flags (218 / 34 / 24): the script or the flagged-id lists. Also save the raw watch-page results for the 8 embedding-off ids and the raw AMC, Bandcamp and other single-link results. Until then those figures and the 61 non-API rows can't be audited.

**Should**
1. CP-0060: change "the clip is gone" to "the clip is no longer at this address".
2. CSV: flag concertonow#3 (wrong version, see CP-0062) instead of "title matches work". Don't class atsicomposers#3 (artist profile) as "Restricted (AMC sale or hire)". Record the retrieved AMC titles rather than the judgement "title matches work".
3. Add "Fails" (or "Defect") to the WP1 category table, or change pilot §8's "worked as written".
4. In LINK-SWEEP.md, note the IMSLP redirects that change the page title: postromsong#5, sprechstimme#4, etude#0, symconc#0. Check the "All are spelling variants…" sentence against the actual 24-id list once it is saved (e.g. balletcour#0–2).
5. CP-0010: add "provisional" to "Each missing score is classed…"; "unpublished" isn't used.
6. REGISTER header "(v2.3, approved)": confirm Justin approved v2.3, or relabel it.
7. WP1 task 2: either record missing performer credits, or list them under "Not done" in LINK-SWEEP.md.
8. Pilot §8: "45 restricted, as expected for Australian works" should say that lauda#4 is a non-Australian store page.
9. Save the spot-check sampling script (seed 20261206) so the draw can be reproduced.

## Builder's response (Claude, 6 Dec 2026)
All 3 Musts and 9 Shoulds applied:
- **Must 1:** the "Playback available" claim is requalified as a recorded flag. WP1.md is left unchanged, since it is approved and allows "Playback available" only when playback is established.
- **Must 2:** the "Metadata retrieved" column now has one definition (2,203), and the per-link category totals are given separately (2,159 / 44 / 1 / 1).
- **Must 3:** the evidence is saved in `sweep/`: `identity-flags.json` with `flags.py` (218 / 34 / 24 reproduce), `watchpage-8.json`, `other-hosts.json` and `sample10.py`.
- **Should 1–9:** applied. CP-0060 now reads "no longer at this address". In the CSV, concertonow#3 is flagged, atsicomposers#3 reclassed and the AMC titles recorded. The Fails category is noted in the report and pilot §8. The four title-changing redirects are listed and the IMSLP sentence is rewritten into four kinds. CP-0010 now says "provisional". The register header gives the approval status. Performer credits are listed under Not done. lauda#4 is identified as the Presto download page.
