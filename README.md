# elitea.github.io

This repository holds two separate ELITEA websites. Each one has its own branch, its own guide and its own way to publish.

## Which site do you want to change?

| | Website | Documentation |
| --- | --- | --- |
| **Address** | [elitea.ai](https://elitea.ai) | [docs.elitea.ai](https://docs.elitea.ai) |
| **What it is** | Public landing page and marketing pages | User guides, release notes, admin guides |
| **Branch** | `main` | `mintlify` |
| **Files** | `web/` | `docs/` |
| **Built with** | Next.js, on GitHub Pages | Mintlify |
| **Goes live** | When someone runs the deploy workflow | Automatically, a few minutes after a merge |
| **Guide** | This page | **[Documentation guide](https://github.com/EliteaAI/elitea.github.io/blob/mintlify/README.md)** |

> [!IMPORTANT]
> **Writing documentation?** Go to the [documentation guide](https://github.com/EliteaAI/elitea.github.io/blob/mintlify/README.md). GitHub suggests `main` as the target of every new pull request, so change it to `mintlify` or to the release branch.

**Never merge `main` and `mintlify` into each other.** They hold different sites.

Found a mistake on either site? Report it in [elitea_community](https://github.com/EliteaAI/elitea_community/issues).

---

The rest of this page is about the website, **elitea.ai**.

## Run the website on your computer

You need [Node.js](https://nodejs.org) 22, the version the deploy workflow uses.

```bash
git clone https://github.com/EliteaAI/elitea.github.io.git
cd elitea.github.io
make install    # install dependencies
make dev        # open http://localhost:3000
```

The page reloads when you save a file. Without `make`, run `npm ci` and then `npm run dev` inside `web/`.

## Find what to change

| To change | Edit |
| --- | --- |
| The home page | `web/src/app/page.tsx` and `web/src/components/HeroSection.tsx` |
| Another page, such as `elitea.ai/about` | `web/src/app/<page>/page.tsx`, here `web/src/app/about/page.tsx` |
| The footer and its links | `web/src/components/Footer.tsx` |
| Links to the documentation | `web/src/lib/constants.ts` |
| The browser title and link previews | `web/src/app/layout.tsx` |
| Images | `web/public/assets/`, used in pages as `/assets/<file>` |
| Colours and fonts | `web/tailwind.config.js` and `web/src/app/globals.css` |

To add a page, create `web/src/app/<page>/page.tsx`. Its address will be `elitea.ai/<page>`.

## Publish a change

```mermaid
flowchart LR
    A["Branch from main"] --> B["Pull request into main"]
    B --> C["One approval"]
    C --> D["Merge"]
    D --> E["Run the deploy workflow"]
    E --> F["Check elitea.ai"]
```

1. Create a branch and make your change.

   ```bash
   git switch main
   git pull
   git switch -c fix/footer-links
   ```

2. Check that the site builds, and push.

   ```bash
   (cd web && npm run build)
   git add .
   git commit -m "Fix footer links"
   git push -u origin HEAD
   ```

3. Open a pull request into `main`. It needs one approval.
4. Merge it. **The website doesn't change yet.**
5. Open [Deploy Landing to GitHub Pages](https://github.com/EliteaAI/elitea.github.io/actions/workflows/deploy-unified.yml), select **Run workflow**, keep the branch `main`, and confirm. You need write access to the repository.
6. When the run is green, open [elitea.ai](https://elitea.ai) and check your change.

**To undo a change,** revert its pull request, merge the revert, and run the workflow again.

## When a documentation page moves

The website links to pages on docs.elitea.ai. All those addresses are in `web/src/lib/constants.ts`. When a documentation page is renamed or removed, check that file and deploy the website again.

## If something goes wrong

| Problem | What to do |
| --- | --- |
| Your change is merged but not on elitea.ai | Run the deploy workflow (step 5) |
| Port 3000 is in use | Stop the other local site, or run `npm run dev -- --port 3001` in `web/` |
| The build fails after you update from `main` | Run `make clean-all`, then `make install` |
| Your documentation pull request shows hundreds of changed files | Its target is `main`. Select **Edit** next to the title and change the target to `mintlify` |

## Repository map

```text
web/                                   The website
├── src/app/                           Pages, one folder per address
├── src/components/                    Shared page parts
├── src/lib/constants.ts               Links to docs.elitea.ai
└── public/                            Images and icons
scripts/dev-landing.sh                 Starts the local site (used by make dev)
Makefile                               Short commands; run make help
.github/workflows/deploy-unified.yml   Publishes elitea.ai
```

## License

[AGPL-3.0](LICENSE)
