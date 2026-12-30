# Copilot instructions: ELITEA documentation

This branch, `mintlify`, is the source of https://docs.elitea.ai. A merge into it is live within minutes.
For the full workflow, see [README.md](../README.md).

## Facts

- Platform: Mintlify. Pages are MDX files in `docs/`. The website elitea.ai is on the `main` branch.
- Navigation, redirects and settings: `docs/docs.json`. A new page needs a navigation entry.
- Preview and checks, run in `docs/` with Node.js 22 or 24: `mint dev`, `mint validate`, `mint broken-links`.
- Content for an unreleased feature goes to the `release/x.y.z` branch, not to `mintlify`.

## Writing rules

The style guides in `docs/styleguides/` are the standard. The rules in `.claude/rules/mdx-*.md` are their short form. Follow them. Most important:

- Every page starts with front matter: `title` and `description`.
- Internal links are relative and have no extension, for example `../chat/chat#share-chats`.
- Callouts: `<Note>` and `<Warning>`. Do not use MkDocs syntax (`!!! note`).
- Images: `<img src="../img/<section>/<page>/<file>.png" alt="…" />` with a relative path and alt text.
- Videos: MP4 under 20 MB in a `<video>` tag.
- New file names are lowercase with hyphens.

## When you move, rename or delete a page

1. Update the navigation in `docs/docs.json`.
2. Add a redirect from the old address in `docs/docs.json`.
3. Correct the links in other pages.

## Release notes

- Current notes: `docs/release-notes/rn-X-Y-Z.mdx`. Older notes: `docs/release-notes/archived/`.
- Archived notes need a redirect from their old address. The redirect `/release-notes/rn_current` must point to the current notes.

## Do not

- Invent features, labels, limits, versions or security notices. Ask when information is missing.
- Rename or reorder navigation groups unless asked.
- Include names, emails, tokens or client data. The repository is public.
