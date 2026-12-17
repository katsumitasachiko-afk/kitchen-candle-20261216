# RESEARCH — Kitchen Candle: Inspired-by Mahogany Teakwood Recipe

3-word angle: right-sized pour

## 1. Requirements + gate
- Competition: Kitchen Candle — Inspired-by Mahogany Teakwood Recipe, $2 FREE, closes 2026-12-17T12:00Z.
- Gate binding: entry.txt 1-1000 chars (our tighter target window: 930-990, dense measurable detail per character).
- Deliverable: main.py (stdlib only, deterministic) writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the dir; runnable twice byte-identical.
- Public notes ONLY: rich mahogany, black teakwood, dark oak, frosted lavender. Original inspired-by recipe in our own words, never a proprietary formula.
- Context: this is a structural fix of our own active entry (rank 6293/6427, blind round 2, paid 3), one session, no commits/submissions.

## 2. Rank/field + saturation
- Field is deeply saturated: 6427 entries and we sit at 97.9% (6293). Blind top is hidden; readable neighbour recipes all publish jar mm + wick code, melt/add/pour temperatures, cure days, and trim/max-burn safety — the table stakes.
- Our old entry failed substantively against those stakes: 10% load on 200g wax = 220g fill crowding an 8oz jar; melt temp too hot; no scent-role explanation; no first-burn melt-pool guidance density.
- Fix: right-sized pour — 180g soy wax + 14g fragrance = 194g fill (~215ml) fits a 240ml/70mm jar with ~25ml headroom; CD-14 wick sized for that bore; melt 75C, add 60C stir 2 min, pour 55C into warmed jar; set 24h, cure 7-14 days; full burn-safety block.

## 3. Rules
- Only the four public notes may be named: rich mahogany, black teakwood, dark oak, frosted lavender.
- Formulation is original inspired-by, written in our own words; never state, imply, or reconstruct a proprietary formula.
- Amounts must be weighable whole grams that visibly add up (arithmetic shown once).
- Steps must suit a first-timer; curing time and burn safety are mandatory content.
- No test/input/output files in the repo; entry artifacts go only to $MAKEFUN_OUTPUT_DIR.

## 4. Judge criteria (priority order)
- Criterion 1: "fit to subject" — satisfied at entry line 1, the exact phrase "Mahogany & Black Teakwood, inspired-by, own recipe, one 240ml/70mm glass tumbler." names the subject and the jar it must fit.
- Criterion 2: "faithful public notes" — satisfied by the exact phrase "rich mahogany 4g + black teakwood 4g + dark oak 3g = 11g woods, frosted lavender 3g as the cool lift" in the entry: only the four public notes, verbatim, woods dominant with lavender as cool lift.
- 3rd: "weighable amounts that add up" — 4+4+3+3=14 and 180+14=194g, arithmetic shown once in the entry.
- 4th: "simple first-timer steps" — melt 75C double boiler, add fragrance at 60C stir 2 min, pour at 55C into warmed jar.
- 5th: "curing + burn safety" — set 24h, cure 7-14 days; trim 5mm, first burn to full melt pool, max 4h, stop at 10mm, never unattended; one sinkhole/wet-spot fix line.

## 5. Candidates (scored /5 per judge priority: fit, notes, amounts, simplicity, safety), risk, selection
| # | Candidate | Fit | Notes | Amt | Simp | Safety | /25 | Risk |
|---|-----------|-----|-------|-----|------|--------|-----|------|
| 1 | Right-sized pour: 180g wax + 14g FO whole-gram split, 240ml/70mm jar, CD-14 wick | 5 | 5 | 5 | 5 | 5 | 25 | Low: arithmetic + jar fit re-checked; char window enforced in main.py |
| 2 | All-woods single note: 14g on mahogany only | 5 | 2 | 5 | 5 | 5 | 22 | Drops 3 public notes — fidelity failure |
| 3 | Three-jar mini set, 2 wicks per jar | 4 | 5 | 3 | 2 | 3 | 17 | Multi-jar math invites crowding errors; steps not first-timer simple |
| 4 | Beeswax/soy 70/30 with wooden wick | 3 | 4 | 4 | 3 | 3 | 17 | Wooden wick sizing unclear for 70mm; crackle gimmick off-subject |
| 5 | Hot-throw-max 12% load, 250g batch | 4 | 5 | 4 | 4 | 2 | 19 | Repeats our overfill failure; sinkhole risk |
| 6 | Teacup upcycle candle | 3 | 4 | 3 | 3 | 2 | 15 | No jar mm/wick code discipline; vessel safety unknown |

Selection: Candidate 1 — the right-sized pour (3-word angle: right-sized pour). It is the only candidate that scores full marks on every judge priority while staying inside the 1-1000 char gate at 930-990 chars; risk is low because every number is whole-gram, additive, and jar-matched, and the script enforces the window deterministically.

---
Fix note: Prior GLM session produced 779-char entry (gate pass but below 930 target) and README lacked entry verbatim + Criterion 1/2 lines; coordinator gate held it. This revision expands main.py ENTRY to 974 chars with dense measurable detail (jar ml+mm, wax GW 464, wick CD-14 tabbed pre-waxed, pre-warm 40C, melt 75C/add 60C stir 2 min/pour 55C, set 24h/cure 7-14d dark, safety trim 5mm/first-burn melt pool edge/max 4h/stop 10mm/never unattended, sinkhole 55C seal reset 1h, scent clause woods dominant no note >30% FO). README now contains final entry verbatim, 3 linked badges, Criterion 1/2 lines quoting exact phrases. Two python3 main.py runs confirmed byte-identical 974 chars.