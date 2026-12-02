# Stage 1: referee-annotated papers, every metric

*AI-generated. Run 2026-11-22. Nothing here is human-checked: every extraction, review and
judgment was made by an AI model. Plan: `../../data-plan.md` (stage 1).*

## Summary

On 54 Nature-family papers with public peer review files (dev2 and test2, 27 each, all published
after the reviewer model's training cutoff):

1. **The current reviewer (v1.0) cannot tell an accepted paper from a first draft.** It raises
   4.5 *must address* items per accepted version (dev2, three runs merged) against 4.6 on the
   same papers' first versions. No review of an accepted version had zero.
2. **Its *must address* items are accurate.** 80% of them match a real referee concern (60% in
   full). Recall of the referees' concerns is 55% (81% counting partial matches).
3. **The candidate v1.1 fixes the first point and holds most of the second.** On the held-out
   test2 set (one run each): *must address* items on accepted versions 3.3 → 0.7, with 7 of 15
   accepted versions at zero; recall 50% → 45% (75% → 73% with partial matches); precision of
   *must address* items 86% → 82%.
4. **Referee requests can be inferred from what changed.** With the reports hidden, 77% of the
   requests the comparison lane inferred match a real concern, and it finds 64% of the real
   concerns (80% of those the authors answered with new data). It agrees with the referees that
   the accepted version answered the request in 81% of cases, and never says "not addressed".

## Data

- `fetch.py` assembled the triples: arXiv v1, the peer review file (Springer's static content),
  and the accepted version: the arXiv version posted after acceptance where there is one,
  otherwise the journal PDF from nature.com (downloaded with the maintainer's permission,
  2026-11-22). `manifest.json` records each source. 32 of the 54 papers have an accepted
  version (17 dev2, 15 test2); the rest are paywalled or Accelerated Article Previews without a
  final PDF. PDFs are not committed. Several PDFs lack the supplementary information.
- `../referee/<id>/referee.json`: the referees' concerns, extracted from each peer review file
  by a Claude Code subagent with `../api/prompts/extract.md` (the experiment 11 prompt): 54
  papers, 921 first-round concerns.
- For 10 of the 54 papers arXiv v1 is not the manuscript the referees first saw (already
  revised, or reviewed at another journal first). They are reviewed but left out of recall and
  precision (`reviewed_matches_v1` in `referee.json`).

Reviews ran as Claude Code subagents (Claude Opus 5.5, the session's default effort), not
through the API harness, so they are not directly comparable with the API-run numbers in
`EVALUATION.md`. The judge is Gemini (`gemini-4-argon`), with the prompt behind `EVALUATION.md`
(`../api/prompts/judge_v2.md`), the review blinded and its points in a seeded random order. The
judge sees each review's items with their tiers, so tier A precision is read off directly
(`judge.py`).

## Results

### Baseline: reviewer v1.0, exhaustive mode, dev2 (`runs/v1.0`)

| | |
|---|---|
| Recall, strict / with partial matches (22 papers) | 54.9% / 80.7% |
| Tier A precision, any match / full match | 80.4% / 59.8% |
| *Must address* per first version (27) | 4.33 |
| *Must address* per accepted version (17) | 4.53 (first versions of the same 17: 4.59) |
| Accepted versions with no *must address* item | 0 of 17 |

### The candidate: v1.1 (`engine-v1.1/`)

v1.1 changes two things in `science.md` and `merge.md`:
- Tier A is absolute: "a referee at a top-tier journal would require this before accepting the
  paper". The prompt says many good papers have no tier A item and a paper ready for publication
  has none, and asks for a last check that moves to B any A item the paper already answers with
  evidence a reasonable referee would accept.
- Every review ends with a verdict: ready, minor revision or major revision.

It was compared with v1.0 in standard mode (one run; v1.0's first exhaustive run, `runs/r1.md`,
is exactly that). A second v1.0 run (`runs/r2.md`) measures run-to-run noise.

| One run each | dev2 v1.0 r1 | dev2 v1.0 r2 | dev2 v1.1 | test2 v1.0 | test2 v1.1 |
|---|---|---|---|---|---|
| Recall, strict | 45.7% | 44.0% | 42.9% | 50.4% | 44.6% |
| Recall, with partial matches | 73.3% | 68.5% | 66.5% | 75.2% | 73.1% |
| Tier A precision (any match) | 82.1% | 82.2% | 83.3% | 86.1% | 82.4% |
| *Must address* per first version | 3.44 | 3.26 | 2.07 | 3.81 | 2.44 |
| *Must address* per accepted version | 3.29 | 3.12 | **1.29** | 3.27 | **0.67** |
| Accepted versions with none | 0/17 | 0/17 | 5/17 | 0/15 | **7/15** |

Recall and precision are on the papers whose v1 matches the reviewed manuscript (22 dev2, 21
test2). test2 was run once, after v1.1 was fixed on dev2.

**Reading.** The tier A rate on accepted versions falls to the plan's target (about one or
fewer) on both sets, and the gap between first and accepted versions opens (test2: 2.4 against
0.7). Tier A precision holds. Recall falls by 2 to 6 points strict and 2 to 7 points with partial
matches; two v1.0 runs differ by 2 to 5 points, so part of the fall is noise, but it is in the
same direction on both sets. v1.1 writes about 10% fewer items. Whether to adopt it is a choice
between those two numbers; it has not been adopted (`engine/` is unchanged).

**The verdict needs work.** v1.1 says "major revision" for 25 of 27 test2 first versions (right
direction) but also for 8 of 15 accepted versions. The tier A count separates the versions
better than the verdict line does.

### Three v1.1 runs merged (dev2)

The same 44 dev2 folders, with two more v1.1 runs each (`runs/r2.md`, `runs/r3.md`) and a merge
with `engine-v1.1/merge.md` (absolute tier A: an item is A only if a run put it there and the
merger agrees a referee would require it). r2, r3 and the merge ran headless (`drive.py`,
`claude -p`, Claude Opus 5.5, 2026-11-22); r1 is the subagent run above.

| dev2 | v1.0 × 3 merged | **v1.1 × 3 merged** | v1.1 one run | v1.0 one run |
|---|---|---|---|---|
| Recall, strict | 54.9% | **50.0%** | 42.9% | 45.7% |
| Recall, with partial matches | 80.7% | **75.0%** | 66.5% | 73.3% |
| Tier A precision (any match) | 80.4% | 78.8% | 83.3% | 82.1% |
| *Must address* per first version (the 17 paired) | 4.59 | 3.06 | 2.18 | 3.53 |
| *Must address* per accepted version | 4.53 | **1.94** | 1.29 | 3.29 |
| Accepted versions with none | 0/17 | 2/17 | 5/17 | 0/17 |
| Verdict "major revision" on accepted versions | | 15/17 | 12/17 | |

**Reading.** Merging three v1.1 runs gains 7 points of recall over one run, as merging did for
v1.0 (9 points), and ends 5 points below v1.0 merged. Its *must address* tier still separates
first from accepted versions (3.1 against 1.9, the largest gap of the four), but the merge keeps
any A item one run raised, so accepted versions get more A items than a single v1.1 run and fewer
reach zero. The verdict line gets worse. Not tried on test2, and dev2 is where v1.1 was written.

### v1.0's runs, re-tiered (v1.2 candidate, dev2)

Finding and tiering, separated: v1.0's three exhaustive runs (the 55% recall above), re-merged
with `engine-v1.2/merge.md`, which keeps every concern as v1.0's merge does but ignores the runs'
own headings and tiers each concern against v1.1's absolute bar, with v1.1's last check of the A
items (`remerge.py`, headless, Claude Opus 5.5, 2026-11-24). Two variants: the merger works from
the reviews alone (**v1.2**), or may also read the paper for the A check (**v1.2p**). No new reviews.

Tier counts, all 44 folders:

| dev2 (17 papers with both versions) | v1.0 × 3 | **v1.2** | v1.2p | v1.1 × 3 |
|---|---|---|---|---|
| *Must address* per first version | 4.59 | **2.59** | 2.35 | 3.06 |
| *Must address* per accepted version | 4.53 | **1.71** | 1.24 | 1.94 |
| Accepted versions with none | 0/17 | 3/17 | 4/17 | 2/17 |
| Items per review (all 27 first versions) | 24.1 | 24.7 | 25.7 | 23.2 |

Judged by Gemini, all 22 first versions (v1.2p stopped at 11 when the project's Gemini spending
cap was reached, and was not finished once it was rejected):

| dev2, 22 papers | v1.0 × 3 | **v1.2** | v1.1 × 3 |
|---|---|---|---|
| Recall, strict | 54.9% | **54.9%** | 50.0% |
| Recall, with partial matches | 80.7% | **80.3%** | 75.0% |
| Tier A precision (any match) | 80.4% | **78.3%** | 78.8% |
| Tier A precision (full match) | 59.8% | **65.0%** | 60.6% |

On the 11 papers judged in every arm, v1.2p matched v1.2's recall (54.9% against 56.1% strict) with
lower tier A precision (67.7% against 72.7%).

**Reading.** Re-tiering keeps the recall of v1.0 × 3 (every concern is kept; the items per review
do not fall) and cuts *must address* by about 40% on first versions and 60% on accepted ones, with
about the same tier A precision. This is the goal: v1.0's recall with v1.1's tiers. Letting the merger
read the paper cuts tier A further but drops its precision (it demotes A items that real referees
did raise), so reviews alone is better. v1.2 became the default in plugin 0.8.0.

### v1.2 on the held-out set (test2)

Frozen before the run: `engine-v1.0/` for two more v1.0 runs per folder (r1 was the earlier
single run) and the v1.0 merge (`t1.0`), then `engine-v1.2/merge.md` on the same three runs
(`t1.2`, reviews alone). Headless, Claude Opus 5.5, 2026-11-24 and 25; all 27 first versions
judged by Gemini.

| test2 | v1.0, one run | v1.1, one run (`--quick`) | v1.0 × 3 | **v1.2** |
|---|---|---|---|---|
| Recall, strict (21 papers) | 50.4% | 44.6% | 61.9% | **60.1%** |
| Recall, with partial matches | 75.2% | 73.1% | 82.6% | **84.5%** |
| Tier A precision (any match) | 86.1% | 82.4% | 80.4% | **83.3%** |
| Tier A precision (full match) | 75.9% | 70.6% | 67.0% | **74.2%** |
| *Must address* per first version (15 papers with both) | 3.87 | 2.33 | 5.20 | **3.13** |
| *Must address* per accepted version | 3.27 | 0.67 | 4.47 | **1.80** |
| Accepted versions with none | 0/15 | 7/15 | 0/15 | **2/15** |
| Items per review (27 first versions) | 23.4 | 20.9 | 25.7 | **25.9** |

**Reading.** The held-out set confirms dev2. Three merged runs find 10 to 12 points more of the
referees' concerns than one run (more than on dev2), and re-tiering keeps that recall while
raising tier A precision and cutting *must address* on accepted versions from 4.5 to 1.8. The
first-to-accepted drop in tier A (3.1 → 1.8) is larger than any arm's but v1.1's one run, which
gets there by finding 15 points less. One v1.1 run still empties tier A on more accepted versions;
v1.2 is the better trade for the stated goal (recall first, then tiering).

### A published referee prompt for comparison (`engine-akhmerov/`, `akhmerov.py`)

The full-text referee prompt of [akhmerov/papers-to-end-all-papers](https://github.com/akhmerov/papers-to-end-all-papers)
(`review/prompts/review-v2.txt`, CC BY 4.0), written for a survey of papers that use language
models: a short, unbiased assessment of reproducibility, writing quality and whether the framing
matches the evidence, with major issues ("would change a main conclusion or how far it can be
trusted") kept apart from minor ones and an explicit instruction not to pad. A careful, public
referee prompt written by a condensed matter physicist is a fair test of how much this project's
method adds. Two variants (`engine-akhmerov/README.md`): **as published**, pointed at
the local PDF of the version under test (it would otherwise read the latest arXiv version, which
already answers the referees), 400-word limit included; and **no cap**, without the limit. One run each
on all 86 versions, headless, Claude Opus 5.5 (the same model as this project's reviewer), the prompt
alone with none of this project's agent instructions. A second session copied each report's major
issues under A and minor under C, unchanged, for the judge. 2026-11-28.

| | His prompt, as published | His prompt, no cap | v1.0, one run | **v1.2 (default)** |
|---|---|---|---|---|
| Recall, strict, dev2 (22 papers) | 16.4% | 25.9% | 55% (3 runs) | **54.9%** |
| Recall, strict, test2 (21 papers) | 13.6% | 26.8% | 50.4% | **60.1%** |
| … with partial matches, test2 | 32.4% | 52.8% | 75.2% | **84.5%** |
| Tier A precision, test2 | 90.2% | 81.1% | 86.1% | **83.3%** |
| Items per review (test2 first versions) | 8.5 | 14.1 | 23.4 | **25.9** |
| *Must address* first → accepted, test2 (15 papers) | 2.27 → 1.60 | 2.87 → 2.27 | 3.87 → 3.27 | **3.13 → 1.80** |
| Accepted versions with none, dev2 + test2 | 0/32 | 0/32 | | 5/32 |

The no-cap variant was first judged on 10 test2 papers (the Gemini spending cap stopped it there; the other 33 were judged on 2026-12-01). On those 10, every arm:

| test2, 10 papers | As published | No cap | v1.1, one run | v1.0, one run | v1.0 × 3 | **v1.2** |
|---|---|---|---|---|---|---|
| Recall, strict | 15.5% | 32.2% | 47.4% | 53.9% | 64.7% | **68.1%** |
| Recall, with partial matches | 35.3% | 57.4% | 77.6% | 79.1% | 87.1% | **87.9%** |
| Tier A precision | 88.2% | 77.3% | 69.2% | 76.3% | 69.6% | **75.0%** |
| Items per review | 7.8 | 12.9 | 20.6 | 24.4 | 27.7 | 28.2 |

**Reading.** v1.2 finds about four times as many of the referees' concerns as the published prompt
(60% against 14% strict on the held-out set), and more than twice as many as the published prompt with its length
limit removed (60% against 27%; dev2 55% against 26%). Most of the gap is in how many concerns are
raised: per item the no-cap variant matches about as often as one v1.0 run (2.5% and 2.2% of the
concerns per item), so this project's edge is a method that keeps finding specific, real concerns
(claims to required evidence to gaps, the condensed matter checklist, three merged runs), not sharper
items. The published prompt's few major issues are precise (88-90% match a referee concern), but its
tiers do not separate accepted from first versions better than v1.2's, and it never reports none on an
accepted version. Its reports spend their space on reproducibility and writing, which referees of these
papers seldom raise. It was built for a different job; this measures what that job leaves out.

**Is the published prompt's tier A more precise?** Not significantly. Pooled over the first versions
of both sets, its major issues match a referee concern 86% of the time, at least partly (74 of 86),
against 81% for v1.2's tier A (102 of 126; Fisher p 0.40 on test2, 0.81 on dev2); fully, 58% against
70% (p 0.13 on test2), in v1.2's favour. Without the cap: 79% and 58% (91 and 67 of 115). It raises
about two major issues per paper against v1.2's three, so the little edge it has is what one expects
from raising fewer. Ideas worth testing rather than numbers to copy: its definition of major ("would
change a main conclusion or how far it can be trusted") as the tier A line in the merge, and the
repository's per-objection verification prompt (`review/prompts/example-verification.txt`: holds,
partly holds, does not hold) on tier A items, aimed at the 11-point gap between partial and full
matches.

### Inference test (`inference/`, `infer_judge.py`)

For the 13 dev2 papers with an accepted version and a matching v1, a subagent ran steps 1 and 3
of `engine/compare.md` on v1 and the accepted version with the referee reports hidden, and
Gemini matched the inferred requests to the real concerns.

| | |
|---|---|
| Inferred requests that match a real concern (precision) | 112 / 146 = 77% |
| Real concerns found (recall) | 146 / 228 = 64% |
| … answered with new data or analysis | 35 / 44 = 80% |
| … answered by argument or rewording | 96 / 153 = 63% |
| … partly answered | 14 / 25 = 56% |
| … not addressed | 1 / 6 = 17% |
| Response judgment: matched requests judged addressed or partly (referees accepted all) | 91 / 112 = 81% |

The other 19% are "unclear" (usually because the accepted version's supplement was missing),
never "not addressed". Concerns answered only in the response letter leave no trace in the paper,
so recall on them is low, as expected. This is the number stage 2 depends on: on papers without
public reports, about four in five inferred requests are real and about two in three real
concerns are recovered.

### Earlier: the pilot

The first six dev2 papers, reviewed before the rest, gave 4.5 *must address* items on first
versions and 4.3 on accepted versions; they are part of `runs/v1.0`.

## Caveats

- One reviewer model and one judge model; the judge has not been checked against physicists on
  these papers (`../judge-audit.md` covers the earlier set).
- Single runs for the v1.0/v1.1 comparison. Exhaustive mode was run for v1.0 only.
- Extractions are AI-made; for several papers the extractor had to infer severity, and some
  peer review files hold only later rounds or a transferred paper's second journal.
- Missing supplements: some items ask for what may be in the supplement, and some inferred
  requests are marked unclear for the same reason.

## Files

- `fetch.py`, `manifest.json`: inputs. `drive.py`: a headless runner for the same reviews
  (`claude -p`), unused here because the CLI's sign-in had expired.
- `runs/<v1.0|v1.1|t1.0|t1.1>/<id>/<v1|accepted>/`: `runs/r*.md` (single runs),
  `science-review.md` (merged, v1.0 dev2), `judge*.gemini.json`.
- `engine-v1.1/`: the candidate prompts.
- `inference/<id>/`: `changes.md`, `inferred.json`, `walkthrough.json`, `judge.gemini.json`.
- `judge.py`, `score.py`, `infer_judge.py`: the metrics.

```bash
python3 research/eval/stage1/score.py dev2 v1.0                          # exhaustive baseline
python3 research/eval/stage1/score.py test2 t1.1 --review runs/r1.md      # v1.1 on test2
python3 research/eval/stage1/infer_judge.py --score
```
