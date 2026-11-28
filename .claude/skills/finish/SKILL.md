---
name: finish
description: Run before telling the user a piece of work in this repository is done, before opening or updating a pull request, and before ending a session. Checks the branch, version bumps, frozen and generated files and privacy (tools/preflight.py), then updates the status page and the evaluation log, verifies every result it will report, pushes and opens the PR.
---

# Finish a piece of work

1. **Mechanical checks.** Run `python3 tools/preflight.py`. Fix every ERROR and rerun until it passes. Report any WARN you leave, and why. CI runs the same script on the PR.
2. **Status page.** Edit `docs/status.md`: move what you finished out of "In progress"; add what the next session needs (a gotcha, a key location, a maintainer decision, with its date); delete what is no longer true. History belongs in git.
3. **Measurements.** If you ran an evaluation:
   - add a numbered entry to `research/eval.md`: what was tested, on which set, the numbers, what did not work;
   - record the runner (API harness, subagent, `drive.py`), the model and effort, the judge, and the cost in `research/eval/costs.csv`;
   - report finding (recall) and tiering (tier A precision, *must address* per first and accepted version) as separate results; never trade recall for a cleaner tier A without the maintainer's OK;
   - never put API-run and subagent-run numbers in one comparison, and never tune on `test22` or `test2`;
   - a number in `EVALUATION.md` comes from rerunning the script that produces it, never from memory;
   - mirror the runs in Langfuse (`research/eval/langfuse_sync.py`), and if a measured prompt changed, run `langfuse_sync.py prompts`.
4. **Generated files.** Rebuild, never hand-merge: the claude.ai zip (`bash scripts/package_skill.sh`), the lab-notes skill copies (`python3 lab-notes/tests/sync_skills.py`), the corpus (`python3 research/corpus/build.py`).
5. **Verify what you will report.** For every claim in your final message, check it: count the remote files after an upload, fetch one score after logging runs, paste a test's output. Say plainly what you did not verify.
6. **Ship.** Commit (the message ends with the attribution line), push, and open or update the PR. Before pushing to a branch that had a PR, `gh pr view`: if it was merged or closed, branch from `origin/main` and open a new PR. The PR body starts "*AI-generated…*", states what changed, the numbers and what was not done, and ends with the attribution line. Never merge it: the maintainer merges.
7. **Reply.** Summarize for the user, link the PR, and end with a TL;DR.

Paper text, review folders, anything under `~/.referee-preview/` and the names of people we talk to are never committed (`AGENTS.md` rule 6).
