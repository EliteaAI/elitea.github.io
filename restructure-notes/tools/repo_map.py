"""Build the repository map of docs/ as it is now (read-only on docs/).

Usage (from elitea.github.io):  python restructure-notes/tools/repo_map.py
Writes:  restructure-notes/repo-map-<day>-<mon>-<year>.md/.json  for today, e.g. repo-map-11-dec-2026
         (rewritten on every run of the same day). repo-map-9-dec-2026 is the frozen state before the
         restructure and is never overwritten.
"""
import json
import os
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

BASELINE = "repo-map-9-dec-2026"          # frozen map of docs/ before the restructure
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()


def map_name(day=None):
    d = day or date.today()
    return f"repo-map-{d.day}-{MONTHS[d.month - 1]}-{d.year}"


def latest_map(notes):
    """Path of the newest dated map json (not the baseline), or None."""
    best = None
    for p in notes.glob("repo-map-*-*-*.json"):
        try:
            dd, mon, yy = p.stem.split("-")[2:5]
            key = (int(yy), MONTHS.index(mon) + 1, int(dd))
        except (ValueError, IndexError):
            continue
        if p.stem != BASELINE and (best is None or key > best[0]):
            best = (key, p)
    return best[1] if best else None
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "kit" / "lib"))
import mdx as M  # noqa: E402

DOCS = M.DOCS
OUT = ROOT / "restructure-notes"


def page_key(p):
    return M.docs_rel(p)[:-4]  # "menus/chat" (URL path without .mdx)


def nav_index(cfg):
    """{page key: 'Tab > Group > Sub'} in navigation order."""
    out = {}

    def walk(node, trail):
        if isinstance(node, str):
            out.setdefault(node, " > ".join(trail))
        elif isinstance(node, list):
            for n in node:
                walk(n, trail)
        elif isinstance(node, dict):
            label = node.get("tab") or node.get("group")
            t = trail + [label] if label else trail
            for k in ("tabs", "groups", "pages"):
                if k in node:
                    walk(node[k], t)

    walk(cfg["navigation"], [])
    return out


def main():
    cfg = json.loads((DOCS / "docs.json").read_text(encoding="utf-8"))
    nav = nav_index(cfg)
    redirects = cfg.get("redirects", [])

    pages = sorted(DOCS.rglob("*.mdx"))
    keys = {page_key(p) for p in pages}
    media_all = {}
    for root, _, files in os.walk(DOCS / "img"):
        for f in files:
            if os.path.splitext(f)[1].lower() in M.MEDIA_EXT:
                media_all[M.docs_rel(Path(root) / f)] = 0

    info = {k: {"title": "", "nav": nav.get(k), "out_pages": [], "inbound": [], "media": [], "broken": []}
            for k in sorted(keys)}

    for p in pages:
        k = page_key(p)
        text = M.read(p)
        if text.startswith("---"):
            for line in text.split("\n")[1:40]:
                if line.startswith("---"):
                    break
                if line.startswith("title:"):
                    info[k]["title"] = line[6:].strip().strip("\"'")
        for r in M.refs(text):
            path, anchor = M.split_target(r["target"])
            if not path or M.EXTERNAL.match(path):
                continue
            ext = os.path.splitext(path)[1].lower()
            cands = M.resolve(p, path)
            if "%" in path:                     # "a%20b.png" for a file named "a b.png"
                cands += M.resolve(p, unquote(path))
            if ext == ".md":                    # "page.md" for "page.mdx": Mintlify accepts it
                cands = [c.with_suffix(".mdx") for c in cands] + cands
            hit = next((c for c in cands if c.is_file()), None)
            if ext in M.MEDIA_EXT:
                if hit:
                    rel = M.docs_rel(hit)
                    info[k]["media"].append({"line": r["line"], "file": rel, "written": r["target"]})
                    media_all[rel] = media_all.get(rel, 0) + 1
                else:
                    info[k]["broken"].append({"line": r["line"], "target": r["target"], "kind": "media"})
            else:
                tk = page_key(hit) if hit and hit.suffix == ".mdx" else None
                if tk in info:
                    info[k]["out_pages"].append({"line": r["line"], "page": tk, "anchor": anchor, "written": r["target"]})
                    info[tk]["inbound"].append({"page": k, "line": r["line"], "anchor": anchor})
                else:
                    info[k]["broken"].append({"line": r["line"], "target": r["target"], "kind": "page"})

    # docs.json references
    nav_missing = [k for k in nav if k not in keys]
    not_in_nav = [k for k in sorted(keys) if k not in nav and not k.startswith("styleguides/")]
    for v in (cfg.get("logo", {}).get("light"), cfg.get("logo", {}).get("dark"), cfg.get("favicon")):
        if v and v.lstrip("/") in media_all:
            media_all[v.lstrip("/")] += 1

    # media folders: {folder: [files, used files, pages using]}
    folders = defaultdict(lambda: {"files": 0, "used": 0, "pages": set()})
    for f, n in media_all.items():
        d = folders[f.rsplit("/", 1)[0]]
        d["files"] += 1
        d["used"] += 1 if n else 0
    for k, v in info.items():
        for m in v["media"]:
            folders[m["file"].rsplit("/", 1)[0]]["pages"].add(k)

    data = {"generated": date.today().isoformat(), "pages": info, "redirects": redirects,
            "nav_missing": nav_missing, "not_in_nav": not_in_nav,
            "media_folders": {f: {**v, "pages": sorted(v["pages"])} for f, v in sorted(folders.items())},
            "orphans": sorted(f for f, n in media_all.items() if n == 0)}
    OUT.mkdir(exist_ok=True)
    # The "before" map is frozen: written only once, never overwritten.
    names = [map_name()] + ([] if (OUT / f"{BASELINE}.json").exists() else [BASELINE])
    for n in names:
        md = render(data, media_all)
        if n == BASELINE:
            md = md.replace("# Repository map: docs/", "# Repository map: docs/ BEFORE the restructure (frozen)", 1)
        (OUT / f"{n}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        (OUT / f"{n}.md").write_text(md, encoding="utf-8")
    print(f"pages {len(info)}, media {len(media_all)}, media folders {len(folders)}, "
          f"orphans {len(data['orphans'])}, broken refs {sum(len(v['broken']) for v in info.values())}")
    print("written: " + ", ".join(f"restructure-notes/{n}.md/.json" for n in names))


def esc(s):
    return str(s).replace("|", "\\|")


def render(d, media_all):
    P = d["pages"]
    L = [f"# Repository map: docs/", "", f"Generated {d['generated']} by `restructure-notes/tools/repo_map.py`. "
         "Do not edit by hand; run the script again after every move.", ""]
    L += ["## Summary", "", "| Item | Count |", "|---|---|",
          f"| Pages (.mdx) | {len(P)} |",
          f"| Media files | {len(media_all)} |",
          f"| Media folders | {len(d['media_folders'])} |",
          f"| Page-to-page links | {sum(len(v['out_pages']) for v in P.values())} |",
          f"| Media references | {sum(len(v['media']) for v in P.values())} |",
          f"| Redirects in docs.json | {len(d['redirects'])} |",
          f"| Broken references (now) | {sum(len(v['broken']) for v in P.values())} |",
          f"| Nav entries with no page | {len(d['nav_missing'])} |",
          f"| Pages not in nav | {len(d['not_in_nav'])} |",
          f"| Orphan media (used nowhere) | {len(d['orphans'])} |", ""]

    # 1. page tree
    L += ["## 1. Pages by folder", "",
          "In: pages that link here. Out: links to other pages. Media: references / media folders used.", ""]
    byfolder = defaultdict(list)
    for k in P:
        byfolder[k.rsplit("/", 1)[0] if "/" in k else "(root)"].append(k)
    for f in sorted(byfolder):
        L += [f"### {f}/" if f != "(root)" else "### (docs root)", "",
              "| Page | Title | Navigation | In | Out | Media | Media folders |", "|---|---|---|---|---|---|---|"]
        for k in sorted(byfolder[f]):
            v = P[k]
            mf = sorted({m["file"].rsplit("/", 1)[0] for m in v["media"]})
            L.append(f"| `{k.rsplit('/', 1)[-1]}.mdx` | {esc(v['title'])} | {esc(v['nav'] or '— not in nav')} | "
                     f"{len(v['inbound'])} | {len(v['out_pages'])} | {len(v['media'])} | "
                     f"{'<br/>'.join('`' + x + '`' for x in mf)} |")
        L.append("")

    # 2. inbound links per page
    L += ["## 2. Inbound links (who links to each page)", "",
          "Consult before moving a page: every row here is a link that must be rewritten.", ""]
    for k in sorted(P):
        inb = P[k]["inbound"]
        if not inb:
            continue
        L += [f"### {k}.mdx ({len(inb)})", "", "| From page | Line | Anchor |", "|---|---|---|"]
        L += [f"| `{i['page']}.mdx` | {i['line']} | {('#' + i['anchor']) if i['anchor'] else ''} |"
              for i in sorted(inb, key=lambda i: (i["page"], i["line"]))]
        L.append("")
    no_in = [k for k in sorted(P) if not P[k]["inbound"]]
    L += [f"Pages with no inbound links ({len(no_in)}): " + ", ".join(f"`{k}`" for k in no_in), ""]

    # 3. media folders
    L += ["## 3. Media folders", "", "| Folder | Files | Used | Pages that use it |", "|---|---|---|---|"]
    for f, v in d["media_folders"].items():
        L.append(f"| `{f}` | {v['files']} | {v['used']} | {', '.join('`' + p + '`' for p in v['pages'])} |")
    L.append("")
    shared = {f: v for f, v in d["media_folders"].items() if len(v["pages"]) > 1}
    L += [f"### Folders used by more than one page ({len(shared)})", "",
          "Moving one of these pages needs a decision: move, copy or leave the shared files.", ""]
    L += [f"- `{f}`: " + ", ".join(f"`{p}`" for p in v["pages"]) for f, v in shared.items()] + [""]

    # 4. docs.json
    L += ["## 4. docs.json", "", "### Redirects", "", "| Source | Destination |", "|---|---|"]
    L += [f"| `{r['source']}` | `{r['destination']}` |" for r in d["redirects"]] + [""]
    L += ["### Nav entries with no page", ""] + [f"- `{k}`" for k in d["nav_missing"]] + ["" if d["nav_missing"] else "None.", ""]
    L += ["### Pages not in nav", ""] + [f"- `{k}`" for k in d["not_in_nav"]] + [""]

    # 5. problems before the move
    L += ["## 5. Broken references now (before any move)", "", "| Page | Line | Kind | Target |", "|---|---|---|---|"]
    for k in sorted(P):
        L += [f"| `{k}.mdx` | {b['line']} | {b['kind']} | `{esc(b['target'])}` |" for b in P[k]["broken"]]
    L.append("")
    L += [f"## 6. Orphan media ({len(d['orphans'])})", "", "<details><summary>Show list</summary>", ""]
    L += [f"- `{f}`" for f in d["orphans"]] + ["", "</details>", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
