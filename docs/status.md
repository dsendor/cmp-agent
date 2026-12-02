# Status: what is in progress and what is next

Agents keep this page current. Update it at the end of a piece of work: move finished items
out, add what you learned that the next session needs. History belongs in git, not here.

## Released

- Version 0.2.0 (`.claude-plugin/plugin.json`): review, apply and contribute commands; the
  dashboard with triage, walk-through, PDF pane, and an optional version comparison page.

## In progress

- Publishing a dashboard as a Claude artifact, as an option after the review, so it can be
  shared as a link. The local `dashboard.html` stays the default.

- Comparing versions after peer review (`/referee-preview:compare`, `docs/revisions.md`):
  a blind review of the revision, inferred referee requests, a Referee feedback view and a
  revision record. Tried once, on a private revision. Next: validate the inference on the
  papers in `research/eval/referee/` whose reports are public, then collect public records
  in `research/eval/revisions/`.

- **Stage 1 corpus** (`research/corpus/`): built and checked against `EVALUATION.md` (recall
  reproduces). The reserve is split into dev2 and test2 (27 each, `split.py --split-reserve`);
  test2 is held out for the new metrics. `eval/recheck_pending.py` rechecks the pending pool
  papers for a peer review file: on 2026-11-22, 0 of 94 had one (the checker found the known
  file for three control papers, on Springer and in PMC), so the pending papers most likely
  never opted in. The reserve gets no new papers from them; new ones come from new publications. `eval/jclub/selections.json` lists the Journal Club's last 12
  months (links and DOIs only: the commentaries carry no licence); 12 papers are in scope.
- **Stage 1 measured** (`research/eval/stage1/README.md`, `EVALUATION.md`, 2026-11-22): every
  stage 1 metric on dev2 and test2 (54 papers, 32 with an accepted version). v1.0's *must
  address* items are accurate (80-86% match a referee concern) but as many on accepted
  versions as on first drafts (test2 one run: 3.3 vs 3.9). The candidate v1.1
  (`research/eval/stage1/engine-v1.1/`, absolute tier A plus a verdict) cuts accepted versions
  to 0.7 (7 of 15 at zero) and loses a few points of recall (test2 strict 50% → 45%).
  **Now the default (plugin 0.8.0): reviewer v1.2**, which separates finding from tiering:
  three runs of the original prompt (`engine/science.md`, the recall) merged by
  `engine/merge.md`, which keeps every concern and tiers each against v1.1's absolute bar.
  Held-out test2 confirms dev2: 60% recall (one run: 50%), *must address* 83% accurate, 1.8 per
  accepted version (three runs merged without re-tiering: 4.5). Against the published referee
  prompt of akhmerov/papers-to-end-all-papers, same model: 14% recall on test2 as published, about
  32% without its length limit, against v1.2's 60% (`research/eval/stage1/README.md`). The no-cap
  variant's judging stopped at 10 of 43 papers on the Gemini spending cap. One v1.1 run
  is `--quick` (`engine/science-quick.md`); its verdict line is not reliable, so the skill does
  not report it. Inference with reports hidden: 77%
  precision, 64% recall. Logged to Langfuse (`langfuse_sync.py stage1`). The CLI is signed in
  again (2026-11-22), so headless batches (`drive.py`) can run.
- **Backups** (`research/corpus/backup.py`): the corpus (Parquet and DuckDB, public build only)
  and the cached paper PDFs go to the private Hugging Face dataset `HF_DATASET_REPO` (`.env`).
  First run 2026-11-22. The script refuses a public repo.
- **Langfuse** (Cloud, US): `research/eval/langfuse_sync.py` creates the datasets (dev30,
  test22, dev2, test2, jclub, stage1-pilot) and logs runs as experiments: the API arms' recall
  on dev30, the Journal Club run and the stage 1 pilot. Langfuse Cloud removed its v3 API on
  2026-11-19, so the script needs SDK v5 (`langfuse>=5.2`), which needs Python 3.10 or later.
  The Hobby plan allows 100 calls a minute: the script retries on 429 and runs two at a time.
- **Journal Club run** (`research/eval/jclub/results.md`, 2026-11-22): 12 expert-recommended
  papers each got 3 to 6 *must address* items (4.2 on average), so the tiers are relative, not
  absolute. The novelty lane's recurring finding: a priority claim contradicted by the paper's own
  references. Four novelty checks were rate-limited by arXiv (run them in sequence) and the lane
  treats companion papers inconsistently.
- **How evals run from now on** (maintainer's decision, 2026-11-22): Claude reviews and Claude
  judging run as Claude Code subagents on the maintainer's plan, not through the API, to save
  money; Gemini (`gemini-4-argon`, through the API) is the second, non-Claude judge. Keys are in
  `.env` in the main checkout (gitignored; names in `.env.example`); all four were checked
  working on 2026-11-22. Subagent runs use the session's model and effort, which differ from the
  API harness's fixed settings: record them, and don't mix their numbers with API-run numbers in
  one comparison.
- **Novelty lane** (`engine/novelty.md`, `agents/novelty-checker.md`): tried once, on a
  public arXiv paper, where it found a cited reference contradicting a priority statement that
  the science review missed. Not yet measured against referees. The project advisor's
  `search.py` and `scripts/arxiv_search.py` are the same script; keep them in step.
- **claude.ai skill bundle** (`skill-bundle/`, `scripts/package_skill.sh`, install guide in
  `claude-ai/README.md`): built, not yet run in claude.ai. The zip in `claude-ai/` is
  committed so users can download it, packaged as a plugin (`referee-preview-claude-ai`; the
  first, skill-folder zip failed some uploaders' validation): rebuild it after changing `engine/`, the scripts it
  copies or the dashboard template (`--check` tells you if it is stale).

## Next

- **Data and evaluation plan** (`research/data-plan.md`): stage 1 is measured. Left from it: a
  physicist rates the *must address* items on two or three accepted versions in their field
  (are they real gaps?) and a 10% check of the extracted concerns. Then
  stage 2 (the larger arXiv-to-published corpus), which the inference result supports.

- **Lab notes plugin** (`lab-notes/`, v0.1.0): setup, note, procedure, learn, plot. Not yet tried on a real
  lab's data. Next: his feedback; eLabFTW export; a hand-annotated messy lab day as the
  benchmark (`lab-notes/docs/record-format.md` is the format).

- **Project advisor plugin** (`project-advisor/`, v0.1.0): one skill, `/project-advisor:choose`.
  Tested only on a made-up example. Next: a blind comparison against a plain "help me choose
  between these" prompt with two or three early-career experimentalists on their own ideas,
  then a 3 to 6 month follow-up on what they picked. Protocol, forms and pass or stop
  criteria: `project-advisor/eval/README.md`. Later: Semantic Scholar and ADS as extra search sources.

- Physicists rate the reviews; run the held-out test papers (`EVALUATION.md`).
- Measure the presentation and copy lanes.
- Word (`.docx`) input.
- A shared record of what has been tried (see the README, "Why this exists").

## Known limits

- OpenAlex has required an API key since February 2026; an unkeyed request returned HTTP 429
  on 2026-11-21. `research/skill/SKILL.md` and `research/prior-work.md` still say it needs
  no key. Check any OpenAlex lookup before relying on it.

- An installed plugin keeps its cached version until the version number changes, so a
  dashboard rebuilt with an old install loses newer features.
- Opening `dashboard.html` straight from disk is less tested than serving it locally.
