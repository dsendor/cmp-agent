#!/usr/bin/env python3
"""Mechanical checks before a branch is reported done or merged. The finish skill
(.claude/skills/finish/) runs it; so does CI on every pull request (.github/workflows/preflight.yml).

    python3 tools/preflight.py              # against origin/main, including uncommitted changes
    python3 tools/preflight.py --base main  # against another base

Exits 1 if any ERROR is found. WARN lines are reported and do not fail. Standard library only.
The layout this script knows about (measured prompts, frozen copies, what users get) is in the
block below: keep it in step with the repository.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --- The layout. -----------------------------------------------------------------------------
MEASURED = ["engine/science.md", "engine/science-quick.md", "engine/merge.md"]  # engine/VERSION
FROZEN = "research/eval/stage1/engine-v"       # frozen prompt copies for reruns: never edited
PLUGINS = {                                    # plugin.json -> paths whose change users get
    ".claude-plugin/plugin.json": ["engine/", "skills/", "agents/", "scripts/", "dashboard/"],
    "lab-notes/.claude-plugin/plugin.json": ["lab-notes/scripts/", "lab-notes/skills/", "lab-notes/hooks/",
                                             "lab-notes/docs/", "lab-notes/agents/"],
}
ZIP_INPUTS = ["engine/", "skill-bundle/", "dashboard/template.html", "scripts/", "LICENSE", "NOTICE"]
STYLE = ["engine/", "skills/", "docs/", "README.md", "EVALUATION.md", "AGENTS.md"]  # no em dashes
MAX_BYTES = 5 * 1024 * 1024
PRIVATE_TERMS = Path.home() / ".referee-preview" / "private-terms.txt"  # local only, never committed
# ----------------------------------------------------------------------------------------------

errors, warns = [], []


def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    if check and r.returncode:
        sys.exit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout


def err(n, msg):
    errors.append(f"ERROR [{n}] {msg}")


def warn(n, msg):
    warns.append(f"WARN  [{n}] {msg}")


def run(n, cmd, label):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        err(n, f"{label} failed:\n    " + (r.stdout + r.stderr).strip().replace("\n", "\n    ")[-1500:])


def zip_check():
    """Rebuild the claude.ai zip and compare it with the committed one by entry names and CRCs.
    package_skill.sh --check compares bytes, which also differ with the build machine's timezone
    and directory order (CI runs on Linux), so a byte mismatch alone is not an error."""
    import zipfile
    r = subprocess.run(["bash", "scripts/package_skill.sh", "--check"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        return
    built, committed = ROOT / "dist" / "referee-preview-skill.zip", ROOT / "claude-ai" / "referee-preview-skill.zip"
    if not built.exists():
        err(6, "claude.ai zip could not be built:\n    " + (r.stdout + r.stderr).strip()[-800:])
        return

    def entries(z):
        with zipfile.ZipFile(z) as f:
            return {i.filename: i.CRC for i in f.infolist() if not i.is_dir()}
    a, b = entries(built), entries(committed) if committed.exists() else {}
    if a != b:
        diff = sorted(set(a) ^ set(b) | {k for k in a.keys() & b.keys() if a[k] != b[k]})
        err(6, f"claude.ai zip is out of date ({len(diff)} file(s), e.g. {diff[0]}): run bash scripts/package_skill.sh")


def version(text):
    try:
        return tuple(int(x) for x in json.loads(text)["version"].split("."))
    except (ValueError, KeyError, json.JSONDecodeError):
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default="origin/main")
    a = ap.parse_args()
    ci = bool(os.environ.get("CI"))
    base = git("merge-base", a.base, "HEAD").strip()

    # Changed files: committed since the base, plus (locally) staged, unstaged and untracked.
    status = {}
    for line in git("diff", "--name-status", "--no-renames", base).splitlines():
        s, path = line.split("\t", 1)
        status[path] = s[0]
    for path in git("ls-files", "--others", "--exclude-standard").splitlines():
        status.setdefault(path, "A")
    changed = sorted(status)
    added = {}  # path -> added lines
    for path in changed:
        if status[path] == "D" or not (ROOT / path).is_file():
            continue
        if status[path] == "A" and path not in git("ls-files", path):
            try:
                added[path] = (ROOT / path).read_text().splitlines()
            except (UnicodeDecodeError, OSError):
                added[path] = []
            continue
        diff = git("diff", "-U0", base, "--", path)
        added[path] = [ln[1:] for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++")]

    def touched(prefixes):
        return [p for p in changed if any(p == x or p.startswith(x) for x in prefixes)]

    # 1, 2: branch and base.
    branch = os.environ.get("GITHUB_HEAD_REF") or git("rev-parse", "--abbrev-ref", "HEAD").strip()
    if branch == "main":
        err(1, "on main: work on a branch and open a PR (AGENTS.md rule 1)")
    elif not ci:
        r = subprocess.run(["gh", "pr", "view", branch, "--json", "state,url"], cwd=ROOT,
                           capture_output=True, text=True)
        if r.returncode == 0:
            pr = json.loads(r.stdout)
            if pr["state"] != "OPEN":
                err(1, f"this branch's PR is {pr['state'].lower()} ({pr['url']}): branch from origin/main "
                       "and open a new PR")
        elif "no pull requests found" not in (r.stderr or "").lower():
            warn(1, "could not check the branch's PR state with gh")
    behind = int(git("rev-list", "--count", f"HEAD..{a.base}").strip() or 0)
    if behind:
        warn(2, f"{behind} commits behind {a.base}: merge or rebase before you push")

    # 3: measured prompts need a VERSION bump and an eval-log entry.
    m = touched(MEASURED)
    if m:
        if "engine/VERSION" not in changed:
            err(3, f"measured prompt changed ({', '.join(m)}) without a change to engine/VERSION")
        if "research/eval.md" not in changed:
            err(3, f"measured prompt changed ({', '.join(m)}) without an entry in research/eval.md")

    # 4: frozen copies.
    for p in changed:
        if p.startswith(FROZEN) and status[p] in "MD":
            err(4, f"frozen prompt copy {'deleted' if status[p] == 'D' else 'edited'}: {p} "
                   "(add a new version folder instead)")

    # 5: plugin versions.
    for manifest, prefixes in PLUGINS.items():
        t = [p for p in touched(prefixes) if not p.endswith("README.md")]
        if not t:
            continue
        old = version(git("show", f"{base}:{manifest}", check=False) or "{}")
        new = version((ROOT / manifest).read_text())
        if old and new and new <= old:
            err(5, f"{len(t)} file(s) users get changed (e.g. {t[0]}) but {manifest} is still "
                   f"{'.'.join(map(str, new))}: bump it (installed copies are cached by version)")

    # 6: the claude.ai zip.
    if touched(ZIP_INPUTS) or "claude-ai/referee-preview-skill.zip" in changed:
        zip_check()

    # 7, 8: lab notes, the lookalike library.
    if touched(["lab-notes/"]):
        run(7, [sys.executable, "lab-notes/tests/run_tests.py"], "lab-notes tests")
    if touched(["research/library/"]):
        run(8, [sys.executable, "research/scripts/check.py"], "library check")

    # 9: privacy (AGENTS.md rule 6).
    for p in changed:
        if status[p] == "D":
            continue
        name = Path(p).name
        if name.startswith(".env") and name != ".env.example":
            err(9, f"environment file: {p}")
        if "referee-preview" in Path(p).parts[:-1]:
            err(9, f"review output folder (referee-preview/): {p}")
        if name.lower().endswith(".pdf"):
            err(9, f"PDF: {p} (papers are not redistributed)")
        f = ROOT / p
        if f.is_file() and f.stat().st_size > MAX_BYTES:
            err(9, f"over {MAX_BYTES // 2**20} MB: {p}")
    if PRIVATE_TERMS.exists():
        terms = [t.strip() for t in PRIVATE_TERMS.read_text().splitlines() if t.strip() and not t.startswith("#")]
        msgs = git("log", "--format=%B", f"{base}..HEAD")
        texts = list(added.items()) + [("commit messages", msgs.splitlines())]
        for path, lines in texts:
            for i, line in enumerate(lines):
                for t in terms:
                    if t.lower() in line.lower():
                        err(9, f"private term from {PRIVATE_TERMS} in {path}: {line.strip()[:80]}")
    elif not ci:
        warn(9, f"no {PRIVATE_TERMS}: names and unpublished titles are not checked "
                "(one per line; the file stays on this machine)")

    # 10: Python compiles.
    for p in changed:
        if p.endswith(".py") and (ROOT / p).is_file():
            try:
                compile((ROOT / p).read_bytes(), p, "exec")
            except (SyntaxError, ValueError) as e:
                err(10, f"{p} does not compile: {e}")

    # 11: status page.
    work = [p for p in changed if not p.endswith(".md") or p.startswith(("engine/", "skills/", "agents/"))]
    if len(work) >= 3 and "docs/status.md" not in changed:
        warn(11, "docs/status.md unchanged: move finished work out and add what the next session needs")

    # 12: house style.
    for p in touched(STYLE):
        if p.endswith(".md"):
            n = sum("—" in ln for ln in added.get(p, []))
            if n:
                warn(12, f"{n} added line(s) with an em dash in {p}")

    # 13: numbers in EVALUATION.md need data behind them.
    if "EVALUATION.md" in changed and any(re.search(r"\d+(\.\d+)?%", ln) for ln in added.get("EVALUATION.md", [])):
        if not touched(["research/eval/", "research/eval.md"]):
            warn(13, "EVALUATION.md has new percentages but nothing under research/eval changed: "
                     "rerun the script that produces them")

    for line in errors + warns:
        print(line)
    print(f"preflight: {len(changed)} changed file(s) against {a.base}; "
          f"{len(errors)} error(s), {len(warns)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
