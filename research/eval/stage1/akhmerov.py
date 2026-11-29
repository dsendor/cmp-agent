#!/usr/bin/env python3
"""Run the referee prompt of akhmerov/papers-to-end-all-papers on the stage 1 papers, for comparison.

    python3 research/eval/stage1/akhmerov.py ak --set dev2 --setup
    python3 research/eval/stage1/akhmerov.py ak-nocap --set dev2 --setup --prompt review-nocap.md

The prompt (engine-akhmerov/review-v2.txt, CC BY 4.0, from https://github.com/akhmerov/papers-to-end-all-papers)
asks for a short referee-style assessment that separates major from minor issues. engine-akhmerov/review.md is
the same prompt pointed at the local PDF of the version under test instead of "the latest arXiv version" (which
would be the revised paper) and without web access; review-nocap.md also drops the 400-word limit.

For each runs/<arm>/<id>/<v1|accepted>/paper.pdf, one headless Claude Code session (`claude -p`) gets the prompt
alone, with none of this project's agent instructions, and writes runs/r1.md. A second session copies that
report's issues into the "A. Must address" (major) and "C. Minor" layout judge.py and score.py read, as
science-review.md, without changing them (engine-akhmerov/structure.md). Existing files are skipped.
"""
import argparse
import datetime
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from drive import claude, setup  # noqa: E402

ENGINE = HERE / "engine-akhmerov"


def job(vdir, prompt_name, model, log):
    raw, out = vdir / "runs" / "r1.md", vdir / "science-review.md"
    if not raw.exists():
        (vdir / "runs").mkdir(exist_ok=True)
        prompt = (ENGINE / prompt_name).read_text().format(ID=vdir.parent.name, PDF=vdir / "paper.pdf", OUT=raw)
        claude(prompt, vdir, model, log)
    if raw.exists() and not out.exists():
        prompt = (ENGINE / "structure.md").read_text() + f"\n\n# This dispatch\n\n- Report: {raw}\n- Output: {out}\n"
        claude(prompt, vdir, model, log)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arm")
    ap.add_argument("--set", default="dev2")
    ap.add_argument("--prompt", default="review.md")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--parallel", type=int, default=10)
    ap.add_argument("--setup", action="store_true")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    if a.setup:
        setup(a.arm, a.set)
    ids = set(json.loads((HERE.parent / "referee" / "split.json").read_text())[a.set])
    base = HERE / "runs" / a.arm
    vdirs = [d for d in sorted(base.glob("*/*")) if d.parent.name in ids and (d / "paper.pdf").exists()
             and (not a.only or f"{d.parent.name}/{d.name}" in a.only)]
    (base / "drive.json").write_text(json.dumps({
        "prompt": f"engine-akhmerov/{a.prompt}", "source": "https://github.com/akhmerov/papers-to-end-all-papers "
        "review/prompts/review-v2.txt (CC BY 4.0)", "structuring": "engine-akhmerov/structure.md", "model": a.model,
        "runner": "claude -p (Claude Code headless, maintainer's plan)", "date": datetime.date.today().isoformat()},
        indent=1) + "\n")
    log = base / "drive.log"
    print(f"{len(vdirs)} versions", flush=True)
    with ThreadPoolExecutor(a.parallel) as ex:
        list(ex.map(lambda d: job(d, a.prompt, a.model, log), vdirs))
    left = [f"{d.parent.name}/{d.name}" for d in vdirs if not (d / "science-review.md").exists()]
    print("not finished:", left or "none", flush=True)


if __name__ == "__main__":
    sys.exit(main())
