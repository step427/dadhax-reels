#!/usr/bin/env python3
# VENDORED COPY of Rook/_tools/web/ship_gate.py for the ship-gate Action (BUILD-QUEUE #42, 2026-12-15).
# Edit the Rook copy, then re-copy here. The local hooks still run the Rook copy.
"""The ship gate: no page reaches main without a PASSing audit record for the exact
bytes being merged.

Prose rules fail. The dadhax-weekly-tool routine has always *said* "zero FAILs or it
does not ship" (SHIP step 3), and Tool 09 sat unmerged for a week while nothing
checked anything (BUILD-QUEUE #25). A rule a session has to remember is a rule that
gets skipped on the busy run. Only code at the point of no return holds -- for the
reel queue that point is publish.py (see publisher/reel_gate.py, the sibling of this
file); for the site it is the merge commit.

    audit_headless.py  ->  writes audits/<stem>-<sha12>.json
    ship_gate.py       ->  refuses the merge unless every touched page has one

The record is keyed to a sha256 of the page's BYTES, not its name or its mtime. Edit
the page after auditing and its record is orphaned: the gate fails and says so. That
is the whole trick -- a stale PASS cannot be laundered into a fresh one.

    python ship_gate.py toolbox.html cabinet-run.html     # explicit pages
    python ship_gate.py --staged                          # pages the pending commit holds
    python ship_gate.py --repo PATH --against origin/main # pages vs a ref

Exit 0 = every page has a clean record. Exit 1 = it does not ship, and the reason is
printed per page. Warnings never block (LONG/DENSE are judgment calls per SITE-NOTES);
FAILs, missing records and ERROR/NO OUTPUT verdicts do. One warning is this file's own:
a page with fillable inputs whose record has no `fills` was audited COLLAPSED, and a
collapsed interactive tool passes for free (BUILD-QUEUE #27).

Installed as the repo's .git/hooks/pre-merge-commit, so `git merge --no-ff` aborts on
its own. Stdlib only. Built 2026-09-18 for BUILD-QUEUE #24d.

WHERE THE RECORDS LIVE (settled 2026-10-13, BUILD-QUEUE #78). Two folders exist and
this gate reads BOTH, beside-the-page first:

    <repo>/audits/            CANONICAL -- tracked, so the record travels with the
                              branch to every machine, and the cloud routine (which has
                              no Rook) can only write here. audit_headless.py writes
                              here whenever the page's folder has an audits/ dir.
    Rook/_tools/web/audits/   the laptop's legacy drop (62 records), still read as a
                              fallback, never the only place looked.

Before this, the Tool 11 v1.1 re-audit landed in the repo folder (reels 4786842) and
the gate, reading only Rook, called a committed clean page unaudited for two days. A
gate that reads a different folder than the auditor writes is #43's orphan record in a
new coat. `audits` arguments below accept one path or a list of paths.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

AUDITS = Path(__file__).resolve().parent / "audits"   # fallback; see docstring
PASSING = {"PASS", "PASS WITH WARNINGS"}


def audit_dirs(audits=AUDITS, *beside):
    """Folders to search, in order: any `beside` dirs (the page's own audits/), then
    `audits` (one path or a list). Duplicates dropped, order kept."""
    dirs = list(beside) + (list(audits) if isinstance(audits, (list, tuple, set)) else [audits])
    seen, out = set(), []
    for d in dirs:
        d = Path(d).resolve()
        if d not in seen:
            seen.add(d); out.append(d)
    return out


def page_sha(page):
    """Must match audit_headless.page_sha byte for byte, or nothing ever passes."""
    return hashlib.sha256(Path(page).read_bytes()).hexdigest()[:12]


def record_for(page, audits=AUDITS):
    """The audit record matching this page's current content, or None."""
    page = Path(page)
    return record_for_bytes(page.stem, page.read_bytes(),
                            audit_dirs(audits, page.resolve().parent / "audits"))


def record_for_bytes(stem, data, audits=AUDITS):
    """The audit record for these exact bytes, or None. Same key as record_for.

    Split out so a caller holding bytes that are not on disk -- a blob read out of
    git, say -- can ask the same question (gate_counts.py, BUILD-QUEUE #24e).
    """
    name = f"{stem}-{hashlib.sha256(data).hexdigest()[:12]}.json"
    for d in audit_dirs(audits):
        f = d / name
        if not f.is_file():
            continue
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
    return None


def check_page(page, audits=AUDITS):
    """Return a list of reasons this page may not ship; empty means it may."""
    page = Path(page)
    if not page.is_file():
        return [f"file not found: {page}"]
    return check_bytes(page.stem, page.read_bytes(),
                       audit_dirs(audits, page.resolve().parent / "audits"))


def check_bytes(stem, data, audits=AUDITS):
    """Reasons these exact bytes may not ship; empty means they may."""
    rec = record_for_bytes(stem, data, audits)
    if rec is None:
        return [f"no audit record for these bytes "
                f"(sha {hashlib.sha256(data).hexdigest()[:12]}) -- "
                f"run audit_headless.py on it"]
    reasons = []
    if rec.get("fail"):
        reasons += [f"FAIL: {f}" for f in rec["fail"]]
    if rec.get("verdict") not in PASSING:
        reasons.append(f"verdict {rec.get('verdict')!r} is not a pass")
    return reasons


# An input/select/textarea carrying an id is something --fill can expand. type=hidden
# is excluded: nothing on screen changes when you set it.
FILLABLE = re.compile(
    rb"""<(?:input|select|textarea)(?![^>]*\stype\s*=\s*['"]?hidden)[^>]*\sid\s*=""", re.I)


def fill_warning(stem, data, audits=AUDITS):
    """Warn if these bytes have fillable inputs but their record has no `fills`.

    Such a page was audited COLLAPSED -- short, tidy, and a meaningless PASS, because
    none of the tool's actual output existed on screen when audit.js measured it.
    Tool 09 shipped that way (BUILD-QUEUE #27, 2026-09-18): its SITE-NOTES entry listed
    no fill values, so the audit had to derive them by reading input ids.

    Never blocks. A page can legitimately carry an input the audit does not need
    expanded, and a gate that cries wolf gets bypassed. Returns a string or None.
    """
    n = len(FILLABLE.findall(data))
    if not n:
        return None
    rec = record_for_bytes(stem, data, audits)
    if rec is None or rec.get("fills"):
        return None
    return (f"{n} fillable input(s) but the audit record has no fills -- "
            f"audited collapsed, so the PASS proves nothing about the expanded tool. "
            f"Re-run: audit_headless.py {stem}.html --fill id=value ... "
            f"(values belong in the page's SITE-NOTES entry)")


def touched_html(repo, against=None):
    """HTML files this change touches, as repo paths.

    Default (hook mode) is the STAGED tree vs HEAD -- literally what the pending merge
    commit will contain. Not MERGE_HEAD: git writes that file only when a merge stops
    for a manual commit, so on a clean auto-merge (the normal ship) it does not exist
    and a gate keyed to it silently passes everything. Found the hard way 2026-09-18,
    by watching an unaudited merge sail through this hook.

    Deleted files are excluded (--diff-filter=d): nothing left to audit, and a removed
    page cannot render badly.
    """
    repo = Path(repo)
    cmd = ["git", "-C", str(repo), "diff", "--name-only", "--diff-filter=d"]
    cmd += [f"HEAD...{against}"] if against else ["--cached", "HEAD"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode:
        print(f"ship_gate: git diff failed: {out.stderr.strip()}", file=sys.stderr)
        return []
    return [repo / p for p in out.stdout.split() if p.endswith(".html")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages", nargs="*", help="page paths; omit with --merge-head/--against")
    ap.add_argument("--repo", default=".", help="repo root (default: cwd)")
    ap.add_argument("--staged", "--merge-head", dest="staged", action="store_true",
                    help="gate the staged tree vs HEAD -- what the pending commit holds (hook mode)")
    ap.add_argument("--against", help="a ref to diff HEAD against instead of the index")
    ap.add_argument("--audits", default=str(AUDITS),
                    help="fallback records folder; <repo>/audits and the page's own "
                         "audits/ are always searched first")
    a = ap.parse_args()
    audits = audit_dirs(a.audits, Path(a.repo) / "audits")

    pages = [Path(p) for p in a.pages]
    if a.staged or a.against:
        pages += touched_html(a.repo, a.against)
    if not pages:
        print("ship_gate: no HTML pages in this change -- nothing to gate")
        return 0

    bad = 0
    for p in sorted(set(pages)):
        p = Path(p)
        reasons = check_page(p, audits)
        if reasons:
            bad += 1
            print(f"BLOCK {p.name}: " + "; ".join(reasons))
        else:
            print(f"ok    {p.name}")
        if p.is_file():
            w = fill_warning(p.stem, p.read_bytes(),
                             audit_dirs(audits, p.resolve().parent / "audits"))
            if w:
                print(f"warn  {p.name}: {w}")
    if bad:
        print(f"\nship gate: {bad} of {len(set(pages))} pages may not ship. "
              f"Audit them, then merge again:\n"
              f"  python {Path(__file__).name} <pages>   (after audit_headless.py <pages> --fill ...)")
    else:
        print(f"ship gate: {len(set(pages))} of {len(set(pages))} pages clear")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
