"""Record how the docs.json navigation changed (read-only on docs/).

Usage (from elitea.github.io):  python restructure-notes/tools/nav_diff.py
Writes:  restructure-notes/navigation-changes.md and .json

Compares the navigation before the tab restructure (BEFORE, frozen) with the current docs/docs.json.
Only the menu changes here: page addresses stay the same, so no redirects are needed.
"""
import json
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOTES = ROOT / "restructure-notes"
BEFORE = "a6d7822^"          # last commit with the old 8 tabs


def load_rev(rev):
    out = subprocess.run(["git", "show", f"{rev}:docs/docs.json"], cwd=ROOT, capture_output=True).stdout
    return json.loads(out.decode("utf-8").lstrip("﻿"))


def places(cfg):
    """page -> (path of tab and groups, hidden?) in menu order."""
    found = {}

    def walk(items, path, hidden):
        for p in items:
            if isinstance(p, str):
                found.setdefault(p, (path, hidden))
            else:
                sub = path + [p["group"]] if "group" in p else path
                walk(p.get("pages") or p.get("groups") or [], sub, hidden or bool(p.get("hidden")))

    for t in cfg["navigation"]["tabs"]:
        walk(t.get("groups") or t.get("pages") or [], [t["tab"]], bool(t.get("hidden")))
    return found


def moved_to(page):
    """New address of a page moved by hand (content-changes.json), if any."""
    f = NOTES / "content-changes.json"
    if not f.exists():
        return None
    for c in json.loads(f.read_text(encoding="utf-8")):
        if c["change"] == "moved" and c["old"].strip("/") == page:
            return c["new"].strip("/")
    return None


STEPS = [("b44a633", "11 Dec 2026")]   # later snapshots: (commit, label), oldest first


def since(_old_cfg, new_cfg):
    """Per-snapshot section: what changed in the menu since that commit."""
    L = []
    for rev, label in reversed(STEPS):
        prev = places(load_rev(rev))
        cur = places(new_cfg)
        tabs_prev = [t["tab"] for t in load_rev(rev)["navigation"]["tabs"]]
        tabs_cur = [t["tab"] for t in new_cfg["navigation"]["tabs"]]
        L += ["", f"## Changes since {label}", "",
              "Archive pages that are out of the menu are still listed on the Legacy Documentation page, "
              "which links to each of them." if (ROOT / "docs" / "archive" / "legacy-documentation.mdx").exists() else "", "",
              f"Tabs on {label}: " + ", ".join(tabs_prev) + ".", "",
              "Tabs now: " + ", ".join(tabs_cur) + ".", "",
              "| Page | On " + label + " | Now |", "|---|---|---|"]
        for p in sorted(set(prev) | set(cur)):
            a, b = prev.get(p), cur.get(p)
            fa = (" > ".join(a[0]) + (" (hidden)" if a[1] else "")) if a else ""
            fb = (" > ".join(b[0]) + (" (hidden)" if b[1] else "")) if b else ""
            if fa != fb:
                if not b:
                    moved = moved_to(p)
                    fb = ("out of the menu" if (ROOT / "docs" / f"{p}.mdx").exists()
                          else f"page moved to `{moved}`" if moved else "page deleted")
                L.append(f"| `{p}` | {fa or 'not in the menu'} | {fb} |")
    return L


def main():
    old_cfg = load_rev(BEFORE)
    new_cfg = json.loads((ROOT / "docs" / "docs.json").read_text(encoding="utf-8").lstrip("﻿"))
    old, new = places(old_cfg), places(new_cfg)
    rows = []
    for p, (path, _) in old.items():
        n = new.get(p)
        if n is None:
            rows.append({"page": p, "old": " > ".join(path), "new": "", "hidden": False,
                         "status": "removed from menu" if (ROOT / "docs" / f"{p}.mdx").exists() else "page deleted"})
        elif n[0] != path or n[1]:
            rows.append({"page": p, "old": " > ".join(path), "new": " > ".join(n[0]), "hidden": n[1],
                         "status": "moved, hidden" if n[1] else "moved"})
    for p, (path, hid) in new.items():
        if p not in old:
            rows.append({"page": p, "old": "", "new": " > ".join(path), "hidden": hid,
                         "status": "added, hidden" if hid else "added"})
    data = {"date": date.today().isoformat(), "before": BEFORE,
            "tabs_before": [t["tab"] for t in old_cfg["navigation"]["tabs"]],
            "tabs_after": [t["tab"] for t in new_cfg["navigation"]["tabs"]],
            "pages": rows}
    (NOTES / "navigation-changes.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")

    gone = [r for r in rows if r["status"] == "removed from menu"]
    L = ["# Navigation changes", "",
         f"The menu in `docs.json` was rebuilt on {data['date']}. Page addresses did not change, so old links keep "
         "working and no redirects were added. Only where pages show in the menu changed.", "",
         "## Tabs", "", "| Before | After |", "|---|---|"]
    for i in range(max(len(data["tabs_before"]), len(data["tabs_after"]))):
        a = data["tabs_before"][i] if i < len(data["tabs_before"]) else ""
        b = data["tabs_after"][i] if i < len(data["tabs_after"]) else ""
        L.append(f"| {a} | {b} |")
    L += ["", f"Pages in the menu: {len(old)} before, {len(new)} after "
          f"({sum(1 for v in new.values() if v[1])} of them hidden).", "",
          "## Pages no longer in the menu", "",
          "These pages still exist and open by their address, but the menu does not show them. "
          "They are candidates for deletion.", "",
          "| Page | Was in |", "|---|---|"]
    L += [f"| `{r['page']}` | {r['old']} |" for r in gone]
    L += ["", "## Deleted pages that were in the menu", "", "| Page | Was in |", "|---|---|"]
    L += [f"| `{r['page']}` | {r['old']} |" for r in rows if r["status"] == "page deleted"]
    L += ["", "## Hidden pages", "",
          "Hidden pages are left out of the menu, search, the sitemap and AI context, "
          "but anyone with the address can still open them.", "",
          "| Page | In |", "|---|---|"]
    L += [f"| `{r['page']}` | {r['new']} |" for r in rows if r["hidden"]]
    L += ["", "## Pages that moved in the menu", "", "| Page | Before | After |", "|---|---|---|"]
    L += [f"| `{r['page']}` | {r['old']} | {r['new']} |" for r in rows
          if r["status"] in ("moved", "added") ]
    L += since(old_cfg, new_cfg)
    (NOTES / "navigation-changes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(rows)} pages changed: {len(gone)} out of menu, "
          f"{sum(r['hidden'] for r in rows)} hidden -> restructure-notes/navigation-changes.md/.json")


if __name__ == "__main__":
    main()
