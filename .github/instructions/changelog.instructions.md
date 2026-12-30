# Specialized Instructions – Release Notes

- Current notes: `docs/release-notes/rn-X-Y-Z.mdx`.
- Older notes: `docs/release-notes/archived/rn-X-Y-Z.mdx`.

For a new release, when the user confirms the version:

1. Move the current notes to `archived/` and correct their relative links.
2. Create the new file in the format of the previous notes.
3. In `docs/docs.json`, update **Latest Release**, **Recent Releases** and **Older Releases**.
4. In `docs/docs.json`, add a redirect from the old address of the archived notes, and point `/release-notes/rn_current` to the new notes.

Rules:

- Do not invent versions, features or CVEs.
- Categorize the items the user gives you. Ask if a category is unclear.
- Work on the `release/x.y.z` branch until the release is approved.
