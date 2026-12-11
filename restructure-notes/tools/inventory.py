"""Build the page inventory of docs/ (read-only on docs/).

Usage (from elitea.github.io):  python restructure-notes/tools/inventory.py
Writes:  restructure-notes/page-inventory.mdx

Columns:
  Page             title from the frontmatter, and the file name
  Editor           last person who changed the page's content in git. Commits made during the restructure
                   that only moved the file, rewrote link/image paths or changed line endings are skipped.
  Latest review    date from the accuracy stamp
  Release          version from the accuracy stamp
  Repo data        code repos and commits from the accuracy stamp
"""
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "kit" / "lib"))
import stamp as S  # noqa: E402

DOCS = ROOT / "docs"
OUT = ROOT / "restructure-notes" / "page-inventory.mdx"
RESTRUCTURE_BASE = "42c57ec"      # restructure/repo after the admin-portal merge, before the first move
NO_STAMP = "not stamped"
EDITOR_OVERRIDES = {"admin-portal/": "Levon Dadayan"}   # folder prefix -> author named by the docs owner


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def norm(text):
    """Text with link/image paths and line endings neutralised: equal norms = path-only change."""
    t = text.replace("\r\n", "\n").lstrip("﻿")
    t = re.sub(r"\]\([^)]*\)", "](X)", t)
    return re.sub(r"\b(src|href)=(\"[^\"]*\"|'[^']*'|\{\"[^\"]*\"\})", r"\1=X", t)


def show(rev, path):
    r = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def editor(rel, restructure):
    """(name, date) of the last commit that changed the page's content."""
    out = git("log", "--follow", "-M", "--name-status", "--format=@%H\t%an\t%as", "--", f"docs/{rel}")
    commits, cur = [], None
    for line in out.splitlines():
        if line.startswith("@"):
            h, name, day = line[1:].split("\t")
            cur = {"h": h, "name": name, "date": day, "old": None, "new": None, "status": ""}
            commits.append(cur)
        elif line.strip() and cur is not None:
            parts = line.split("\t")
            cur["status"] = parts[0]
            cur["old"], cur["new"] = (parts[1], parts[2]) if parts[0].startswith(("R", "C")) else (parts[1], parts[1])
    for c in commits:
        if c["h"] in restructure:
            if c["status"] == "R100":
                continue
            before, after = show(c["h"] + "^", c["old"]), show(c["h"], c["new"])
            if before is not None and after is not None and norm(before) == norm(after):
                continue
        return c["name"], c["date"]
    return ("not in git", "") if not commits else (commits[-1]["name"], commits[-1]["date"])


def title(text):
    m = re.search(r"^title:\s*(.+?)\s*$", text.split("\n---", 1)[0], re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def cell(s):
    return str(s).replace("|", "\\|").replace("{", "&#123;").replace("}", "&#125;").replace("<", "&lt;")


def main():
    restructure = set(git("rev-list", f"{RESTRUCTURE_BASE}..HEAD").split())
    rows = defaultdict(list)
    counts = {"pages": 0, "stamped": 0, "full": 0}
    for p in sorted(DOCS.rglob("*.mdx")):
        rel = p.relative_to(DOCS).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").lstrip("﻿")
        st = S.read(text)
        name = next((v for k, v in EDITOR_OVERRIDES.items() if rel.startswith(k)), None) or editor(rel, restructure)[0]
        repos = "<br/>".join(f"{k} `{b}@{s}`" for k, (b, s) in st["repos"].items())
        counts["pages"] += 1
        counts["stamped"] += st["present"]
        counts["full"] += bool(st["present"] and st["date"] and len(st["repos"]) == len(S.REPOS))
        folder = rel.rsplit("/", 1)[0] if "/" in rel else ""
        rows[folder].append((f"{cell(title(text))}<br/>`{p.name}`", cell(name),
                             st["date"] or ("—" if st["present"] else NO_STAMP),
                             st["version"] or NO_STAMP, repos or ("—" if st["present"] else NO_STAMP)))

    L = ["---", 'title: "Page inventory"', "---", "",
         f"Generated {date.today().isoformat()} by `restructure-notes/tools/inventory.py` from the current `docs/` "
         "and its git history. Not published. Run the script again to refresh it.", "",
         "- **Editor**: the last person who changed the page's content. Restructure commits that only moved the file "
         "or rewrote link and image paths are skipped. "
         + "".join(f"Pages in `{k}` show their author, {v}, as set by the docs owner. " for k, v in EDITOR_OVERRIDES.items()),
         "- **Latest review**, **Release**, **Repo data**: from the page's accuracy stamp. "
         f"\"{NO_STAMP}\" means the page has no stamp; \"—\" means the stamp has no such field.", "",
         "| Item | Count |", "|---|---|",
         f"| Pages | {counts['pages']} |", f"| Pages with a stamp | {counts['stamped']} |",
         f"| ...with date and all 3 repos | {counts['full']} |", ""]
    top = defaultdict(list)
    for f in rows:
        top[f.split("/", 1)[0]].append(f)
    head = "| Page | Editor | Latest review | Release | Repo data |\n|---|---|---|---|---|"
    for t in sorted(top, key=lambda x: (x != "", x)):
        L += [f"## {t + '/' if t else '(docs root)'}", ""]
        for f in sorted(top[t], key=lambda x: (x != t, x)):
            if f != t:
                L += [f"### {f}/", ""]
            L += [head] + [f"| {' | '.join(r)} |" for r in rows[f]] + [""]
    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"pages {counts['pages']}, stamped {counts['stamped']}, full stamps {counts['full']} -> {OUT.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
