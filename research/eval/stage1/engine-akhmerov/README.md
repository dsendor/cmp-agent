# A published referee prompt, for comparison

`review-v2.txt` is the full-text referee prompt of
[akhmerov/papers-to-end-all-papers](https://github.com/akhmerov/papers-to-end-all-papers)
(`review/prompts/review-v2.txt`, commit `ba45bbb`), the study behind a Journal Club for Condensed
Matter Physics commentary on papers that use language models. It is copied unchanged, under that
repository's CC BY 4.0 licence for text (see `NOTICE`).

That prompt was written for a different job, a short assessment of reproducibility, writing and
overclaiming for a survey, not a pre-submission review. It is run here on the stage 1 papers to see
how many of the referees' concerns a careful general-purpose referee prompt finds.

| File | What changed |
|---|---|
| `review.md` | Reads the local PDF of the version under test, not "the latest arXiv version" (which for these papers is the revised one, already answering the referees) and not the web (the runner has no web access). Otherwise verbatim, including the 400-word limit. |
| `review-nocap.md` | As `review.md`, without "Keep the review under 400 words." |
| `structure.md` | Not part of the published prompt. A second session copies the report's major issues under "A. Must address" and its minor issues under "C. Minor", unchanged, so `judge.py` and `score.py` can read it. |

Runner: `../akhmerov.py`. Model: Claude Opus 5.5, the same as for this project's reviewer (the
published study ran the prompt on GPT-6.1 Sol).
