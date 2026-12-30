# ELITEA documentation

This branch, `mintlify`, holds everything published on **[docs.elitea.ai](https://docs.elitea.ai)**. This page is the guide for Content Writers and anyone else who changes the documentation.

> [!IMPORTANT]
> **A merge into `mintlify` is live within minutes.** Content about an unreleased feature belongs in the [release branch](#prepare-documentation-for-a-release), not here.

Looking for the website, elitea.ai? It is on the [`main` branch](https://github.com/EliteaAI/elitea.github.io/tree/main). Only want to report a mistake? Use [elitea_community](https://github.com/EliteaAI/elitea_community/issues).

**On this page:** [Choose your branch](#choose-your-branch) · [Set up](#set-up-once) · [Change a page](#change-a-page) · [Prepare a release](#prepare-documentation-for-a-release) · [Page tasks](#common-page-tasks) · [Checklist](#before-you-ask-for-a-review) · [Problems](#if-something-goes-wrong)

## Choose your branch

Ask one question: **can users see this in ELITEA today?**

| Your change | Start from | Pull request into | Goes live |
| --- | --- | --- | --- |
| **Yes:** a fix, a clearer text, a missing page for an existing feature | `mintlify` | `mintlify` | Minutes after the merge |
| **No:** a new or changed feature of the next release, or its release notes | `release/x.y.z` | `release/x.y.z` | When the release is published |

```mermaid
flowchart LR
    F["Fix for current docs"] -->|pull request| M["mintlify"]
    N["Docs for the next release"] -->|pull request| R["release/x.y.z"]
    R -->|"one pull request, the day before the release"| M
    M -->|automatic| L["docs.elitea.ai"]
```

Never use `main` for documentation. GitHub selects it by default, so check the target of every pull request.

## Set up once

**Only fixing a typo?** You can skip this. See [Fix a typo in the browser](#fix-a-typo-in-the-browser).

You need:

- A GitHub account with write access to this repository. Ask the ELITEA team if you can't push
- [Git](https://git-scm.com) and an editor, such as [VS Code](https://code.visualstudio.com)
- [Node.js](https://nodejs.org) 22 (22.20 or newer) or 24. The preview tool doesn't start on version 25 or newer
- The Mintlify preview tool:

```bash
npm install -g mint
```

Then get the files. The images make this a large download.

```bash
git clone --branch mintlify https://github.com/EliteaAI/elitea.github.io.git
cd elitea.github.io
```

## Change a page

Run the commands from the `elitea.github.io` folder.

1. **Get the latest version and create a branch.**

   ```bash
   git switch mintlify
   git pull
   git switch -c update/chat-attachments
   ```

2. **Edit the page.** Pages are `.mdx` files in `docs/`. The address shows you the file: `docs.elitea.ai/chat/attachments` is `docs/chat/attachments.mdx`.

3. **Preview it** at `http://localhost:3000`. This is your only preview, because pull requests don't get one online.

   ```bash
   cd docs
   mint dev
   ```

   The page reloads when you save. Press **Ctrl+C** to stop the preview.

4. **Run the checks,** then go back to the main folder.

   ```bash
   mint validate
   mint broken-links
   cd ..
   ```

5. **Commit and push.**

   ```bash
   git add .
   git commit -m "Update chat attachments"
   git push -u origin HEAD
   ```

6. **Open a pull request into `mintlify`.** Say what changed and link the issue, for example `EliteaAI/elitea_issues#1234`. It needs one approval.

7. **Merge, then check the live page.** The change is out when **Mintlify Deployment** on the latest `mintlify` commit is green. Delete your branch.

### Name your branch

| Start with | For |
| --- | --- |
| `fix/` | Typos, broken links, formatting |
| `update/` | Changes to existing content |
| `feature/` | Documentation of a new feature |
| `rn/` | Release notes |
| `restructure/` | Moved or reorganised pages |

For release work, add the version: `update/chat-2.1.0`.

### Fix a typo in the browser

1. Find the page in [`docs/`](docs) and make sure the branch selector shows `mintlify`.
2. Select the pencil icon and correct the text.
3. Select **Commit changes**, then **Create a new branch**.
4. Check that the pull request goes into `mintlify`, and create it.
5. Get one approval, merge, and check the live page.

## Prepare documentation for a release

ELITEA ships about once a month. Each release has one documentation branch, `release/x.y.z`, for example `release/2.1.0`. It collects all pages for that release and keeps them hidden until the release is approved.

| When | Step |
| --- | --- |
| Work on the release docs starts | [1. Create the release branch](#1-create-the-release-branch) |
| While features are built and tested | [2. Write the feature pages](#2-write-the-feature-pages) |
| Testing week | [3. Draft the release notes](#3-draft-the-release-notes) |
| Last days before the release | [4. Get the branch ready](#4-get-the-branch-ready) |
| The day before, after the GO decision | [5. Publish](#5-publish) |
| After the release | [6. Fix things in mintlify](#6-fix-things-in-mintlify) |

### 1. Create the release branch

One person does this once per release. Check the [list of branches](https://github.com/EliteaAI/elitea.github.io/branches) first.

```bash
git switch mintlify
git pull
git switch -c release/2.1.0
git push -u origin release/2.1.0
```

### 2. Write the feature pages

Work as in [Change a page](#change-a-page), with two differences: start from the release branch, and send the pull request to it.

```bash
git fetch
git switch release/2.1.0
git pull
git switch -c update/chat-2.1.0
```

These pull requests need one approval too. Ask another writer.

### 3. Draft the release notes

The notes for 2.1.0 go in `docs/release-notes/rn-2-1-0.mdx`. Start with the issues of the release [milestone](https://github.com/EliteaAI/elitea_issues/milestones), on a new branch:

```bash
git fetch
git switch release/2.1.0
git pull
git switch -c rn/2.1.0
```

**With Claude Code,** open this repository and run the [release notes skill](.claude/skills/release-notes/README.md). It needs Python 3 and the [GitHub CLI](https://cli.github.com), signed in. The first command creates the file, archives the previous notes and updates the navigation.

```text
/release-notes init 2.1.0 <release date>
/release-notes new 7011 6958
/release-notes changed 6896
/release-notes fixed 7173 6725
/release-notes known 7128
/release-notes intro
/release-notes status
```

**By hand:**

1. Move the previous notes to `docs/release-notes/archived/` and correct their relative links.
2. Create the new file.
3. Update **Latest Release**, **Recent Releases** and **Older Releases** in `docs/docs.json`.

**Both ways, update two redirects** in `docs/docs.json`, under `redirects`. Without them, existing links to the release notes break.

- Add one for the notes you archived:

  ```json
  {
    "source": "/release-notes/rn-2-0-9",
    "destination": "/release-notes/archived/rn-2-0-9"
  }
  ```

- Find `/release-notes/rn_current` and change its destination to the new notes, `/release-notes/rn-2-1-0`. The website's **Changelog** link uses it.

Then commit, push, and open a pull request into `release/2.1.0`.

### 4. Get the branch ready

1. Bring in the fixes that went live in the meantime:

   ```bash
   git switch release/2.1.0
   git pull
   git fetch origin mintlify
   git merge --no-edit origin/mintlify
   git push
   ```

   If Git reports a conflict, continue with step 2 of [Solve a conflict](#solve-a-conflict).

2. Preview the whole release: new pages, navigation, images and links.
3. Look for leftovers: search `docs/` for `TODO` and for missing screenshots.
4. Open the pull request **`release/2.1.0` → `mintlify`**, titled `Release/2.1.0`. **Don't merge it yet.**
5. Ask the PO/PM to review the release notes.

### 5. Publish

1. Wait for the **GO** decision. If the release moves, the pull request waits too.
2. The day before the release, check that the pull request is approved, and merge it with **Create a merge commit**. Don't squash: it would lose the history of the release.
3. When **Mintlify Deployment** is green, open docs.elitea.ai and check the release notes, two or three new pages, and one link to the previous release notes.

### 6. Fix things in mintlify

The release branch is now closed. Send every later fix **once, into `mintlify`**. Don't repeat it in `release/2.1.0`: nobody reads that branch any more.

A hotfix that users can see also needs a line in the release notes, in the same way.

## Common page tasks

### Add a page

1. Create the file in the section it belongs to, with a lowercase name and hyphens: `docs/chat/share-a-chat.mdx`.
2. Start it with a title and a description:

   ```mdx
   ---
   title: "Share a chat"
   description: "Give other people access to a chat."
   ---
   ```

3. Add it to the navigation in `docs/docs.json`, without `docs/` and `.mdx`: `"chat/share-a-chat"`. A page that isn't there doesn't appear in the menu.

> [!WARNING]
> Every page in `docs/` on `mintlify` can be opened by its address, even when it isn't in the menu. Don't keep drafts there.

### Move, rename or delete a page

1. Move the file and update `docs/docs.json`.
2. Add a redirect from the old address to the new one, as in the [release notes example](#3-draft-the-release-notes).
3. Correct the links in other pages. `mint broken-links` lists them.
4. If the website links to the page, [update the link there](https://github.com/EliteaAI/elitea.github.io/blob/main/README.md#when-a-documentation-page-moves) and deploy the website.

### Add an image or a video

- Put it in `docs/img/`, in folders that match the page: `docs/img/chat/attachments/`.
- Use a relative path, with one `../` for each folder between the page and `docs/`: `../img/` in `docs/chat/attachments.mdx`, `../../img/` in `docs/toolkits/code/`. Describe the image for someone who can't see it:

  ```mdx
  <img src="../img/chat/attachments/upload-menu.png" alt="Attachment menu with the upload option." />
  ```

- Use PNG for screenshots and SVG for diagrams.
- Use MP4 under 20 MB for videos, with a video tag:

  ```mdx
  <video src="../img/chat/attachments/upload-a-file.mp4" controls />
  ```

- Hide names, emails, tokens and client data. This repository is public.

### Write in the ELITEA style

| Guide | Answers |
| --- | --- |
| [Language](docs/styleguides/language.mdx) | Tone, grammar, punctuation |
| [Wording and formatting](<docs/styleguides/wording and formatting.mdx>) | Titles, lists, links, highlighting |
| [Usage dictionary](<docs/styleguides/usage dictionary.mdx>) | Which word to use |
| [Visual standards](<docs/styleguides/visual standards.mdx>) | Screenshots, diagrams, videos |

### Let Claude Code check your text

Open the repository folder in Claude Code and ask in your own words:

- "Check this page for spelling and style"
- "Fix the broken links on this page"
- "Which pages link to attachments.mdx?"

It reports first and changes only what you approve. It checks the form of the text, not whether the facts are right. It needs Python 3.10 or newer, available as `python`. See the [kit guide](.claude/kit/README.md).

## Before you ask for a review

- [ ] The target branch is right: `mintlify` for live features, `release/x.y.z` for the next release
- [ ] I followed the steps in ELITEA myself, and the labels match the screen
- [ ] The page looks right in the preview, in light and dark mode
- [ ] `mint validate` passes, and `mint broken-links` lists nothing new
- [ ] New pages are in `docs/docs.json`; moved pages have a redirect
- [ ] Images have alt text and show no private data

## If something goes wrong

| Problem | What to do |
| --- | --- |
| `mint` says your Node version is not supported | Install Node.js 22 or 24 |
| The preview doesn't start | Run `mint validate`. A missing comma in `docs.json` or an unclosed tag is the usual cause |
| The page isn't in the menu | Add it to `docs/docs.json` |
| The pull request shows hundreds of changed files | The target is wrong. Select **Edit** next to the title and change it |
| The pull request has conflicts | [Solve a conflict](#solve-a-conflict) |
| You merged, but the page is old | Check **Mintlify Deployment** on the latest commit. If it failed, the previous version stays online |
| Something unreleased went live | Revert the pull request on GitHub and merge the revert at once |

### Solve a conflict

A conflict means that two people changed the same lines. In documentation it is usually `docs/docs.json`.

1. Bring the target branch into yours. For a pull request into a release branch, use `origin/release/2.1.0` instead of `origin/mintlify`.

   ```bash
   git switch update/chat-attachments
   git fetch
   git merge --no-edit origin/mintlify
   ```

2. Open each file that Git lists. Keep the right lines, often those from both sides, and delete the `<<<<<<<`, `=======` and `>>>>>>>` markers.
3. Check and save the result:

   ```bash
   cd docs
   mint validate
   cd ..
   git add .
   git commit --no-edit
   git push
   ```

## Repository map

```text
docs/
├── docs.json         Navigation, redirects and site settings
├── index.mdx         Home page
├── img/              Images and videos
├── release-notes/    Current notes; older ones in archived/
├── styleguides/      Writing rules
└── …                 One folder per topic: chat, agents, toolkits, …
.claude/              Claude Code helpers for writers
restructure-notes/    Records of the December 2026 reorganisation; not published
```

## License

[AGPL-3.0](LICENSE)
