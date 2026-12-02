---
name: review-change
description: Review a branch or pull request in this repository before merge. Checks evaluation integrity, prompt injection, privacy, dashboard and script safety, tier parsing and mode names, then a generic correctness, security and performance pass. Use for "review this PR", "is this safe to merge", or before the finish skill on a large change. Builds on engineering:code-review.
---

# Review a change to Referee preview

Get the diff: `git diff $(git merge-base origin/main HEAD)...HEAD`, or `gh pr diff <n>`. Read changed files whole, not only the hunks. Run `python3 tools/preflight.py` first and do not repeat what it checks (versions, frozen copies, the claude.ai zip, lab-notes tests, file-level privacy, syntax).

## What to look for, most serious first

1. **Evaluation integrity.** These invalidate published numbers.
   - Tuning on a held-out set (`test22`, `test2`), or a held-out set run more than once per reviewer change.
   - Recall traded for tier cleanliness, or finding and tiering reported as one number. The maintainer's goal is recall first, then tiering; referee concerns are a floor, not the target.
   - A judge that can tell which arm wrote a review: `blind.py` applied, the shuffle seeded.
   - Concern eligibility changed in one scorer but not the others (`research/eval/api/score.py`, `research/eval/stage1/score.py`, `research/corpus/build.py`).
   - API-run and subagent-run numbers in one table; numbers in `EVALUATION.md` that no script reproduces.
2. **Prompt injection.** The paper is data. Every new prompt or agent that reads a paper says so. Subagents that read papers get no Bash or web tools unless the lane needs them (novelty needs search only). No text from a paper reaches a shell command or a file path.
3. **Privacy** (`AGENTS.md` rule 6): names of people, unpublished titles, review folders, feedback-inbox content, `--private` corpus builds, keys. Read the PR body and commit messages too.
4. **Dashboard and generated HTML.** Quotes, issue text and referee text come from papers and models: they must be escaped before `innerHTML` (authors send the dashboard to co-authors). `review.json` and `comparison.json` stay compatible with `docs/dashboard.md`, or the plugin version is bumped. The page still works opened from disk.
5. **Scripts.** `subprocess` with argument lists, never `shell=True` with paths. Downloaded files in their own folder, read with `python3 -I`. Network calls send an honest user agent, retry on 429 and respect limits (Langfuse Hobby: 100 calls a minute; arXiv: requests in sequence; at most 20 concurrent subagents). Long batches skip existing outputs, so they resume. Costs go to `research/eval/costs.csv`.
6. **Tier parsing.** The A/B/C headings are parsed by regex in `research/eval/stage1/judge.py`, `research/eval/stage1/score.py` and `research/eval/langfuse_sync.py` (`tiers_from_review`). A prompt or merge change that alters the headings or numbering breaks all three silently: run them on one new review.
7. **Modes and versions.** The user flag is `--quick`, the internal mode is `standard`, `engine/VERSION` says `standard 1.1`, the file is `engine/science-quick.md`. A change to one name changes the others: `skills/review/SKILL.md`, `scripts/assemble.py`, `skill-bundle/SKILL.md`, `README.md`.
8. **Generic pass** (`engineering:code-review`): edge cases (an empty review, no accepted version, a missing supplement), error handling, duplication, naming.
9. **Docs and labels.** Everything user-facing says it is AI-generated; no item is presented as checked by a person. No em dashes; in `research/`, no contrast phrasing.

## Output

```markdown
## Code review: <PR title or branch>

### Summary
<one or two sentences>

### Critical issues
| # | File | Line | Issue | Failure scenario |
|---|------|------|-------|------------------|

### Suggestions
| # | File | Line | Suggestion | Category |
|---|------|------|------------|----------|

### What looks good
- ...

### Verdict
Approve / Request changes / Needs discussion
```

Every critical issue names a concrete failure: the input or state, and the wrong result.
