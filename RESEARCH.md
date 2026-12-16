# Research: Kitchen Candle - Inspired by Mahogany Teakwood

## 1. Requirements and gate
The submission must be a single kitchen-ready DIY scented candle card inspired by Bath and Body Works Mahogany Teakwood, but only its public scent notes are allowed as source material: rich mahogany, black teakwood, dark oak, and frosted lavender. It must not claim to reproduce or disclose a proprietary formula. The card needs whole-gram amounts for wax and fragrance, an explicit fragrance split that sums to the load, a concrete wick weight/type/size and vessel diameter, the wax/fragrance/total arithmetic, a load percentage, melting/mixing/pouring temperatures in C, ordered beginner-followable steps, a cure time, and one practical burn-safety note. Use a named vessel size so the fill is credible. The binding output gate is `/output/entry.txt`, UTF-8, 1-1000 characters, and not only whitespace. I will target 900-980 characters including the trailing LF, so the text is close to the limit without wasting space. The generator must write exactly one final LF, create the output directory, and be deterministic, ASCII-only, Python 3 standard library only. Verification must run the program to a temporary output, check exact character count including LF, word count, whole-gram arithmetic, total fill, load calculation, and the checklist phrases appearing verbatim.

## 2. RANK and field
Our own submissions at opening are 0. The supplied field count is 5738 rival submissions. Contents and scores are blind: I do not read or claim to read any rival content or score, and the only readable rival information is titles. The title clusters likely to saturate are bare copies of the competition title, with lavender about 277, soy about 259, poured about 200, load about 177, wick about 135, jar about 120, and cure about 115. Therefore a generic title, or a recipe with only a scent name and no quantities, enters the crowded cluster. The likely winning pattern, inferred from the judge brief and the 16 Dec lesson, is a short complete recipe with a specific original blend, integer gram measurements, a vessel and matching wick, temperatures and cure days, plus safety numbers. Decimal 0.01 g precision was observed to lose badly, so the proposed card uses whole grams and shows sums. A practical maker-note angle is more differentiated than another lavender/soy/poured title.

## 3. Rules
The gate is binding: a missing, non-UTF-8, empty, whitespace-only, or over-1000-character `/output/entry.txt` is never judged. The entry target is 900-980 characters including the trailing LF; shorter text is not a virtue, and filler is not useful. Pairwise judging gives margin 1-5 in both orders; the first differing criterion decides. There are three Swiss rounds and a playoff for the top five. Rival contents/scores are blind, so no ranking claim can be based on reading them. Quota is five per day with Force_Last as the fallback rule. Ties go to the smaller text. I will not git commit or submit; this is a local build only. The public-note wording is the only scent source: the card is an inspired-by blend, never a proprietary formula claim.

## 4. Judge criteria, in priority order
1. "It is a complete, short, simple DIY scented candle recipe inspired by Mahogany Teakwood and built only from its public notes, and anything that is not one loses to any recipe on the subject."
2. "It works the public notes faithfully: rich mahogany and black teakwood, dark oak and frosted lavender sit in a believable original blend rather than in a claimed copy of the proprietary formula."
3. "Its amounts are weighable and add up to a pourable candle: wax, fragrance load and wick size are clear, in grams or equally concrete units, with proportions that fill a vessel and set into a real candle."
4. "Its melting, mixing and pouring steps are followable by a first-timer, in order and without gaps, and it names a curing time."
5. "It close with one sound burn-safety note a maker should really follow, drawn from candle-making practice rather than filler."

## 5. Candidates, scoring, editorial risk, and choice
Scores are 1-5 for each criterion, in the judge-priority order.

| Candidate | 1 | 2 | 3 | 4 | 5 | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| A. measured autumn woods | 5 | 5 | 5 | 5 | 5 | Veto: none; revise only if a phrase drops or a gram is ambiguous. |
| B. lavender soy jar | 5 | 4 | 4 | 4 | 4 | Revise: overlaps the soy/lavender/jar title cluster and is less specific. |
| C. wick-first teak blend | 4 | 5 | 5 | 4 | 4 | Revise: underplays the first-timer sequence and cure time. |
| D. poured oak study | 4 | 4 | 5 | 4 | 4 | Revise: title-like and does not distinguish the blend enough. |
| E. cozy teak pour | 4 | 4 | 3 | 4 | 3 | Veto: generic quantities and no credible safety detail. |

3-word angle: measured autumn woods

Chosen candidate: A. Saturation check: it avoids the bare-title crowd and the crowded lavender/soy/poured/load/wick/jar/cure title clusters by leading with a measured, maker-note angle; the card itself still names the useful practical details. The final entry contains these checklist phrases verbatim:
Criterion 1: "It is a complete, short, simple DIY scented candle recipe inspired by Mahogany Teakwood and built only from its public notes, and anything that is not one loses to any recipe on the subject." -> "DIY scented candle"
Criterion 2: "It works the public notes faithfully: rich mahogany and black teakwood, dark oak and frosted lavender sit in a believable original blend rather than in a claimed copy of the proprietary formula." -> "original blend; public notes only"
Criterion 3: "Its amounts are weighable and add up to a pourable candle: wax, fragrance load and wick size are clear, in grams or equally concrete units, with proportions that fill a vessel and set into a real candle." -> "total fill = 200 g + 20 g = 220 g"
Criterion 4: "Its melting, mixing and pouring steps are followable by a first-timer, in order and without gaps, and it names a curing time." -> "Steps: 1) Weigh 200 g wax."
Criterion 5: "It close with one sound burn-safety note a maker should really follow, drawn from candle-making practice rather than filler." -> "Trim the wick to 5 mm before every burn"
