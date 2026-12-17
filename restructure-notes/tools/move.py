"""Move docs pages (and their media) by plan, rewriting every link, nav entry and redirect.

Usage (from elitea.github.io):
  python restructure-notes/tools/move.py preview <plan.txt>   # no changes; writes restructure-notes/previews/<plan>.md
  python restructure-notes/tools/move.py apply   <plan.txt>   # moves files, rewrites links, updates docs.json and the change log
  python restructure-notes/tools/move.py report               # unused media and empty folders left in docs/img

Plan file: one move per line, paths under docs/, pages without .mdx. '#' starts a comment.
  menus/settings/ -> platform/settings/        folder: every page under it (subfolders too)
  menus/chat -> platform/chat                  one page (overrides a folder line)
  img/menus/x/a.png -> img/platform/a.png      one media file (overrides the automatic rule)

Media rules (one file, never copies):
  - the owner of a used file is the page whose img folder holds it (img/<page path>/...), if that page uses it;
    otherwise its only user; otherwise (shared) the first page in this plan that uses it.
  - when the owner moves, the file moves: img/<new page path>/<rest of its path> for files already in the
    owner's img folder, img/<new page path>/<file name> for the others.
  - unused files never move. No page is moved and nothing is written when the preview has errors.
"""
import json
import os
import posixpath
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote, unquote

TOOLS = Path(__file__).resolve().parent
NOTES = TOOLS.parent
ROOT = NOTES.parent
sys.path.insert(0, str(ROOT / ".claude" / "kit" / "lib"))
import mdx as M  # noqa: E402  (regexes and blanking of code/comments only)

DOCS = ROOT / "docs"
MEDIA_EXT = M.MEDIA_EXT
LOG_JSON = NOTES / "changelog.json"
LOG_MD = NOTES / "changelog.md"
LOG_PAGES_MD = NOTES / "changelog-pages.md"     # short copy: pages only, no media


# ---------- files and text ----------
def scan():
    files = set()
    for root, _, names in os.walk(DOCS):
        for n in names:
            rel = (Path(root) / n).relative_to(DOCS).as_posix()
            if rel.endswith(".mdx") or posixpath.splitext(rel)[1].lower() in MEDIA_EXT:
                files.add(rel)
    return files


def load(rel):
    raw = (DOCS / rel).read_bytes().decode("utf-8")
    bom = raw.startswith("﻿")
    raw = raw[1:] if bom else raw
    crlf = "\r\n" in raw
    return raw.replace("\r\n", "\n"), (bom, crlf)


def save(rel, text, fmt):
    bom, crlf = fmt
    t = text.replace("\n", "\r\n") if crlf else text
    (DOCS / rel).write_bytes((("﻿" if bom else "") + t).encode("utf-8"))


def key(rel):
    return rel[:-4]


def url(k):
    if k == "index":
        return "/"
    return "/" + (k[:-6] if k.endswith("/index") else k)


def imgdir(k):
    return "img/" + (k[:-6] if k.endswith("/index") else k)


# ---------- references with positions ----------
def ref_spans(text):
    """Yield (start, end) of every link/media target in prose (code and comments skipped)."""
    b = M.blank(text)
    for m in M.MD_LINK.finditer(b):
        g = 3 if m.group(3) is not None else 4
        yield m.start(g), m.end(g)
    for m in M.TAG.finditer(b):
        a0 = m.start(2)
        for am in M.ATTR.finditer(m.group(2)):
            if am.group(1) not in ("src", "href"):
                continue
            v = am.group(2)
            pad = 2 if v.startswith("{") else 1
            yield a0 + am.start(2) + pad, a0 + am.end(2) - pad


def resolve(files, lower, page, path):
    """(docs-relative file, form, encoded) or None. form: file | noext | index."""
    if not path or M.EXTERNAL.match(path) or path.startswith(("#", "{", "$")):
        return None
    absolute = path.startswith("/")
    base = "" if absolute else posixpath.dirname(page)
    for p, enc in ((path, False), (unquote(path), True)):
        j = posixpath.normpath(posixpath.join(base, p.lstrip("/")))
        if j.startswith(".."):
            return None
        ext = posixpath.splitext(j)[1].lower()
        if ext in MEDIA_EXT or ext == ".mdx":
            cands = [(j, "file")]
        elif ext == ".md":                      # "page.md" written for "page.mdx" (Mintlify accepts it)
            cands = [(j[:-3] + ".mdx", "md")]
        else:
            cands = [(j + ".mdx", "noext"), (j + "/index.mdx", "index")]
        for c, form in cands:
            hit = c if c in files else lower.get(c.lower())
            if hit:
                return hit, form, enc and p != path
    return None


def write_target(old_path, form, enc, new_target, new_page):
    if form == "noext":
        t = new_target[:-4]
    elif form == "md":
        t = new_target[:-4] + ".md"
    elif form == "index":
        t = new_target[:-10] if new_target.endswith("/index.mdx") else new_target[:-4]
    else:
        t = new_target
    if old_path.startswith("/"):
        s = "/" + t
    else:
        s = posixpath.relpath(t, posixpath.dirname(new_page) or ".")
        if not s.startswith("../"):            # bare "page" links break in Mintlify after a move; keep "./"
            s = "./" + s
    if old_path.endswith("/") and not s.endswith("/"):
        s += "/"
    return quote(s, safe="/._-~") if enc else s


# ---------- plan ----------
def read_plan(plan_path, files):
    pages = {f for f in files if f.endswith(".mdx")}
    folder, single, media, errors = [], {}, {}, []
    order = []
    for n, line in enumerate(Path(plan_path).read_text(encoding="utf-8").splitlines(), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        if "->" not in line:
            errors.append(f"plan line {n}: no '->'")
            continue
        a, b = (x.strip().strip("/") if x.strip().endswith("/") else x.strip() for x in line.split("->", 1))
        a, b = a.lstrip("/"), b.lstrip("/")
        if line.split("->")[0].strip().endswith("/"):
            hits = sorted(p for p in pages if p.startswith(a + "/"))
            if not hits:
                errors.append(f"plan line {n}: no pages under {a}/")
            folder.append((a, b, hits))
        elif a.startswith("img/"):
            if a not in files:
                errors.append(f"plan line {n}: media {a} not found")
            media[a] = b
        else:
            a, b = (x[:-4] if x.endswith(".mdx") else x for x in (a, b))
            if a + ".mdx" not in pages:
                errors.append(f"plan line {n}: page {a}.mdx not found")
            single[a + ".mdx"] = b + ".mdx"
            order.append(a + ".mdx")
    pmap = {}
    for a, b, hits in folder:
        for p in hits:
            pmap[p] = b + p[len(a):]
            order.append(p)
    pmap.update(single)
    pmap = {o: n for o, n in pmap.items() if o != n}
    seen, ordered = set(), []
    for p in order:
        if p in pmap and p not in seen:
            seen.add(p)
            ordered.append(p)
    return {p: pmap[p] for p in ordered}, media, errors


# ---------- the whole computation (no writes) ----------
def compute(plan_path):
    files = scan()
    lower = {f.lower(): f for f in files}
    pages = sorted(f for f in files if f.endswith(".mdx"))
    pmap, mover, errors = read_plan(plan_path, files)

    # all references
    refs = {}                      # page -> [(s, e, path, target, form, enc)]
    users = defaultdict(list)      # media -> [pages]
    texts = {}
    for p in pages:
        text, fmt = load(p)
        texts[p] = (text, fmt)
        out = []
        for s, e in ref_spans(text):
            raw = text[s:e]
            path = re.split(r"[?#]", raw, maxsplit=1)[0]
            r = resolve(files, lower, p, path)
            if r:
                out.append((s, s + len(path), path) + r)
                if posixpath.splitext(r[0])[1].lower() in MEDIA_EXT and p not in users[r[0]]:
                    users[r[0]].append(p)
        refs[p] = out

    # media ownership
    page_keys = {key(p): p for p in pages}
    mmap, why = {}, {}
    for f, us in users.items():
        if f in mover:
            mmap[f], why[f] = mover[f], "set in plan"
            continue
        conv = None
        d = posixpath.dirname(f)
        while d.startswith("img/"):
            k = d[4:]
            if k in page_keys or (k + "/index") in page_keys:
                conv = page_keys.get(k) or page_keys[k + "/index"]
                break
            d = posixpath.dirname(d)
        if conv in us:
            if conv in pmap:
                mmap[f] = imgdir(key(pmap[conv])) + f[len(imgdir(key(conv))):]
                why[f] = "in its page's folder" if len(us) == 1 else "in its owner's folder (shared)"
            continue
        movers = [p for p in pmap if p in us]
        if movers:
            mmap[f] = imgdir(key(pmap[movers[0]])) + "/" + posixpath.basename(f)
            why[f] = "only user moves" if len(us) == 1 else "shared: first page in plan that uses it"
    mmap = {o: n for o, n in mmap.items() if o != n}

    # collisions
    fmap = {**pmap, **mmap}
    dest = defaultdict(list)
    for o, n in fmap.items():
        dest[n.lower()].append(o)
    for n, os_ in dest.items():
        if len(os_) > 1:
            errors.append(f"several files would move to {fmap[os_[0]]}: {', '.join(os_)}")
        elif n in lower and lower[n] not in fmap:
            errors.append(f"{fmap[os_[0]]} already exists (moving {os_[0]})")

    # link rewrites
    edits = {}                     # old page path -> [(s, e, old, new, line)]
    for p in pages:
        newp = fmap.get(p, p)
        out = []
        for s, e, path, tgt, form, enc in refs[p]:
            if p not in fmap and tgt not in fmap:
                continue
            new = write_target(path, form, enc, fmap.get(tgt, tgt), newp)
            if new != path:
                out.append((s, e, path, new, texts[p][0].count("\n", 0, s) + 1))
        if out:
            edits[p] = out

    # docs.json
    cfg_text, cfg_fmt = load("docs.json")
    nav_text, sep, red_text = cfg_text.partition('"redirects"')
    kmap = {key(o): key(n) for o, n in pmap.items()}
    nav_changes = [(k, v) for k, v in kmap.items() if f'"{k}"' in nav_text]
    cfg = json.loads(cfg_text)
    existing = cfg.get("redirects", [])
    umap = {url(k): url(v) for k, v in kmap.items()}
    red_updates = [(r["source"], r["destination"], umap[r["destination"]]) for r in existing if r["destination"] in umap]
    new_red = [(url(k), url(v)) for k, v in kmap.items()]
    sources = {r["source"] for r in existing}
    for s, _ in new_red:
        if s in sources:
            errors.append(f"docs.json already has a redirect from {s}")
    for r in existing:
        if r["source"] in {d for _, d in new_red}:
            errors.append(f"redirect source {r['source']} would hide the moved page there")
    for logo in (cfg.get("favicon"), *(cfg.get("logo") or {}).values()):
        if isinstance(logo, str) and logo.lstrip("/") in fmap:
            errors.append(f"docs.json logo/favicon {logo} would move; not supported")

    return dict(files=files, pages=pages, pmap=pmap, mmap=mmap, why=why, users=users, edits=edits, texts=texts,
                nav_changes=nav_changes, red_updates=red_updates, new_red=new_red, errors=errors,
                cfg_text=cfg_text, cfg_fmt=cfg_fmt, nav_text=nav_text, sep=sep, red_text=red_text)


# ---------- preview ----------
def render_preview(name, c):
    pm, mm, us = c["pmap"], c["mmap"], c["users"]
    L = [f"# Move preview: {name}", "", f"Generated {date.today().isoformat()}. Nothing has been changed.", ""]
    if c["errors"]:
        L += ["## ERRORS (apply is blocked)", ""] + [f"- {e}" for e in c["errors"]] + [""]
    nedits = sum(len(v) for v in c["edits"].values())
    shared = [f for f in mm if len(us[f]) > 1]
    staying = sorted({f for p in pm for f, u in us.items() if p in u and f not in mm})
    L += ["## Summary", "", "| Item | Count |", "|---|---|",
          f"| Pages moved | {len(pm)} |", f"| Media files moved | {len(mm)} |",
          f"| ...of them shared with other pages | {len(shared)} |",
          f"| Media used by moved pages that stays | {len(staying)} |",
          f"| Links rewritten | {nedits} in {len(c['edits'])} pages |",
          f"| Nav entries changed | {len(c['nav_changes'])} |",
          f"| Redirects added / updated | {len(c['new_red'])} / {len(c['red_updates'])} |", ""]
    L += ["## Pages", "", "| Old URL | New URL |", "|---|---|"]
    L += [f"| `{url(key(o))}` | `{url(key(n))}` |" for o, n in pm.items()] + [""]
    if shared:
        L += ["## Shared media that moves (check these)", "", "| File | New place | Why | Also used by |", "|---|---|---|---|"]
        for f in shared:
            L.append(f"| `{f}` | `{mm[f]}` | {c['why'][f]} | {', '.join('`' + key(p) + '`' for p in us[f] if p not in pm)} |")
        L.append("")
    if staying:
        L += ["## Media used by moved pages that stays", "",
              "The owner of these files does not move in this plan; the moved pages' links are rewritten to them.", ""]
        L += [f"- `{f}` (owner folder stays; used by {', '.join('`' + key(p) + '`' for p in us[f])})" for f in staying] + [""]
    L += ["## All media moves", "", "<details><summary>Show list</summary>", "", "| Old | New | Why |", "|---|---|---|"]
    L += [f"| `{o}` | `{n}` | {c['why'][o]} |" for o, n in mm.items()] + ["", "</details>", ""]
    L += ["## Link rewrites", "", "<details><summary>Show list</summary>", ""]
    for p, ed in c["edits"].items():
        L += [f"### {p}" + (f" → {pm[p]}" if p in pm else ""), "", "| Line | Was | Is |", "|---|---|---|"]
        L += [f"| {ln} | `{o}` | `{n}` |" for _, _, o, n, ln in ed] + [""]
    L += ["</details>", "", "## docs.json", "", "Navigation:", ""]
    L += [f"- `{a}` → `{b}`" for a, b in c["nav_changes"]] or ["- none"]
    L += ["", "Redirects added:", ""] + [f"- `{a}` → `{b}`" for a, b in c["new_red"]]
    L += ["", "Existing redirects updated (no chains):", ""]
    L += [f"- `{s}`: `{a}` → `{b}`" for s, a, b in c["red_updates"]] or ["- none"]
    return "\n".join(L) + "\n"


# ---------- apply ----------
def apply_moves(name, c):
    pm, mm = c["pmap"], c["mmap"]
    fmap = {**pm, **mm}
    new_texts = {}
    for p, ed in c["edits"].items():
        text, fmt = c["texts"][p]
        for s, e, _, new, _ in sorted(ed, reverse=True):
            text = text[:s] + new + text[e:]
        new_texts[p] = (text, fmt)
    for o, n in fmap.items():
        os.renames(DOCS / o, DOCS / n)
    for p, (text, fmt) in new_texts.items():
        save(fmap.get(p, p), text, fmt)

    # docs.json: nav strings, redirect destinations, new redirects (text edits, layout kept)
    nav = c["nav_text"]
    for a, b in c["nav_changes"]:
        nav = nav.replace(f'"{a}"', f'"{b}"')
    red = c["red_text"]
    for _, a, b in c["red_updates"]:
        red = re.sub(r'("destination"\s*:\s*)"' + re.escape(a) + '"', lambda m: m.group(1) + f'"{b}"', red)
    if c["new_red"]:
        close = red.rindex("]")
        body = red[:close].rstrip()
        add = ",\n".join(f'    {{ "source": "{a}", "destination": "{b}" }}' for a, b in c["new_red"])
        red = body + ("," if body.rstrip().endswith("}") else "") + "\n" + add + "\n  " + red[close:]
    out = nav + c["sep"] + red
    json.loads(out)
    save("docs.json", out, c["cfg_fmt"])

    # change log
    log = json.loads(LOG_JSON.read_text(encoding="utf-8")) if LOG_JSON.exists() else []
    log = [b for b in log if b["batch"] != name]
    log.append({"batch": name, "date": date.today().isoformat(),
                "pages": [{"old": url(key(o)), "new": url(key(n)), "old_file": o, "new_file": n} for o, n in pm.items()],
                "media": [{"old": o, "new": n} for o, n in mm.items()]})
    LOG_JSON.write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding="utf-8")
    render_log(log)


DELETED_JSON = NOTES / "deleted.json"   # [{"url": live URL, "last_file": file it had when deleted, "date": ...}]


def render_log(log):
    deleted = json.loads(DELETED_JSON.read_text(encoding="utf-8")) if DELETED_JSON.exists() else []
    gone = {d["last_file"] for d in deleted}
    changes = json.loads((NOTES / "content-changes.json").read_text(encoding="utf-8")) if (NOTES / "content-changes.json").exists() else []
    later = {c["old"]: c["new"] for c in changes if c["change"] == "moved"}     # moves made by hand after a batch
    L = ["# ELITEA docs restructure: change log", "",
         "Pages that moved, with their old and new addresses. Old addresses keep working: they redirect to the new ones.",
         "Pages that were deleted are listed in the last section; their old addresses no longer work.", ""]
    for b in log:
        L += [f"## {b['date']}: {b['batch']}", "", f"{len(b['pages'])} pages, {len(b['media'])} media files moved.", "",
              "| Old URL | New URL |", "|---|---|"]
        L += [f"| `{p['old']}` | " + ("deleted later (see Deleted pages)" if p["new_file"] in gone
                                      else f"`{later.get(p['new'], p['new'])}` (moved later)" if p["new"] in later
                                      else f"`{p['new']}`") + " |"
              for p in b["pages"]]
        L += ["", MEDIA_START, "<details><summary>Media files moved</summary>", "", "| Old | New |", "|---|---|"]
        L += [f"| `{m['old']}` | `{m['new']}` |" for m in b["media"]] + ["", "</details>", MEDIA_END, ""]
    if deleted:
        L += ["## Deleted pages", "", "These pages no longer exist. Where a redirect is listed, the old address "
              "opens that page; otherwise it shows \"page not found\".", "",
              "| Old URL | Deleted on | Redirects to |", "|---|---|---|"]
        L += [f"| `{d['url']}` | {d['date']} | " + (f"`{d['redirect']}`" if d.get("redirect") else "None") + " |"
              for d in deleted] + [""]
    if changes:
        L += ["## Merged, added, moved and rewritten pages", "",
              "Changes made by hand, outside the move batches: page content, moves, new pages and fixed redirects. Admin Portal pages were never published, so they need no redirects.", "",
              "| Date | Change | Old URL | New URL | Note | Commit |", "|---|---|---|---|---|---|"]
        L += [f"| {c['date']} | {c['change']} | " + (f"`{c['old']}`" if c["old"] else "") + f" | `{c['new']}` | {c['note']} | `{c['commit']}` |"
              for c in changes] + [""]
    if (NOTES / "navigation-changes.md").exists():
        L += ["## Navigation changes", "",
              "The menu was rebuilt into 7 tabs. Addresses did not change. Where each page now shows in the menu, "
              "and which pages are hidden or out of the menu, is in [Navigation changes](./navigation-changes.md).", ""]
    if (NOTES / "deleted-media.md").exists():
        L += ["## Deleted media", "",
              "Media files deleted during the restructure: unused files, and files removed with deleted or updated pages. "
              "The full list, and how to restore a file, is in [Deleted media](./deleted-media.md).", ""]
    full = "\n".join(L)
    LOG_MD.write_text(full.replace(MEDIA_START + "\n", "").replace(MEDIA_END + "\n", ""), encoding="utf-8")
    LOG_PAGES_MD.write_text(pages_only(full, log), encoding="utf-8")


MEDIA_START, MEDIA_END = "<!-- media -->", "<!-- /media -->"


def pages_only(full, log):
    """The change log without media: batches with no moved pages are dropped, media lists removed."""
    import re
    t = re.sub(re.escape(MEDIA_START) + r".*?" + re.escape(MEDIA_END) + r"\n", "", full, flags=re.S)
    for b in log:
        if not b["pages"]:
            t = re.sub(rf"## {re.escape(b['date'])}: {re.escape(b['batch'])}\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    t = re.sub(r"(\d+) pages, \d+ media files moved\.", r"\1 pages moved.", t)
    t = t.replace("# ELITEA docs restructure: change log",
                  "# ELITEA docs restructure: page changes\n\nShort version of `changelog.md`: pages only. "
                  "Moved media files are listed in the full change log.", 1)
    t = re.sub(r"\n## Deleted media\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", t)


def check_after():
    subprocess.run([sys.executable, str(TOOLS / "repo_map.py")], check=True)
    from repo_map import BASELINE, latest_map
    before = json.loads((NOTES / f"{BASELINE}.json").read_text(encoding="utf-8"))
    now = json.loads(latest_map(NOTES).read_text(encoding="utf-8"))
    log = json.loads(LOG_JSON.read_text(encoding="utf-8")) if LOG_JSON.exists() else []
    back = {}
    for b in reversed(log):                       # new key -> original key, through all batches
        for p in b["pages"]:
            o, n = key(p["old_file"]), key(p["new_file"])
            back[n] = back.get(o, o)
    old = {(k, x["target"]) for k, v in before["pages"].items() for x in v["broken"]}
    new = [(k, x) for k, v in now["pages"].items() for x in v["broken"] if (back.get(k, k), x["target"]) not in old]
    print(f"broken references: {sum(len(v['broken']) for v in now['pages'].values())} now, "
          f"{len(old)} before the restructure, NEW: {len(new)}")
    for k, x in new:
        print(f"  NEW {k}.mdx:{x['line']} {x['kind']} {x['target']}")
    return not new


def report():
    files = scan()
    from repo_map import latest_map
    cur = latest_map(NOTES)
    data = json.loads(cur.read_text(encoding="utf-8")) if cur else None
    if not data:
        sys.exit("run repo_map.py first")
    empty = []
    for root, dirs, names in os.walk(DOCS / "img", topdown=False):
        if not os.listdir(root):
            empty.append(Path(root).relative_to(DOCS).as_posix())
    L = ["# Unused media and empty folders", "", f"Generated {date.today().isoformat()}.", "",
         f"## Unused media files ({len(data['orphans'])})", ""] + [f"- `{f}`" for f in data["orphans"]]
    L += ["", f"## Empty folders ({len(empty)})", ""] + [f"- `{d}`" for d in empty]
    (NOTES / "unused-media.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"unused media {len(data['orphans'])}, empty folders {len(empty)} -> restructure-notes/unused-media.md")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("preview", "apply", "report"):
        sys.exit(__doc__)
    if sys.argv[1] == "report":
        return report()
    plan = Path(sys.argv[2])
    name = plan.stem
    c = compute(plan)
    (NOTES / "previews").mkdir(exist_ok=True)
    (NOTES / "previews" / f"{name}.md").write_text(render_preview(name, c), encoding="utf-8")
    print(f"pages {len(c['pmap'])}, media {len(c['mmap'])}, links {sum(len(v) for v in c['edits'].values())} "
          f"in {len(c['edits'])} pages, nav {len(c['nav_changes'])}, redirects +{len(c['new_red'])}/~{len(c['red_updates'])}, "
          f"errors {len(c['errors'])}")
    for e in c["errors"]:
        print("  ERROR", e)
    print(f"preview: restructure-notes/previews/{name}.md")
    if sys.argv[1] == "apply":
        if c["errors"]:
            sys.exit("apply blocked: fix the errors first")
        apply_moves(name, c)
        ok = check_after()
        print("change log: restructure-notes/changelog.md")
        print("DONE, no new broken references" if ok else "DONE, but there are NEW broken references (see above)")


if __name__ == "__main__":
    main()
