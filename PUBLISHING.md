# Publishing

The site is built with [MkDocs](https://www.mkdocs.org/) and the
[Material](https://squidfunk.github.io/mkdocs-material/) theme from the Markdown
in `EzyUtilities/docs`, so the pages keep working in GitBook and outside it.

## How it works

- `mkdocs.yml` holds the navigation, the theme and the Markdown extensions.
- `hooks/site_assets.py` copies `EzyUtilities/docs/.gitbook/assets` into the
  built site, because MkDocs skips dot-directories. The pages keep their
  GitBook image paths, so both renderers find the same files.
- `hooks/check_images.py` runs after the build and fails it when a page points
  at an image the site does not ship, which is what a renamed screenshot looks
  like after a GitBook sync.
- `.github/workflows/docs.yml` builds the site on every push to `main` and
  publishes it to GitHub Pages.

## GitBook sync

The space is connected to this repository and edits made in GitBook arrive as
commits such as `GITBOOK-12: change request with no subject merged in GitBook`.
`EzyUtilities/gitbook-docs.yaml` is the file GitBook reads: it names the space,
the `utilities` key and the `./docs` directory the pages live in.

To make the sync two-way, so commits pushed here also reach the space, the
direction is switched on the GitBook side — the repository cannot force it:

1. GitBook → **Ezy Utilities** space → **Settings → Integrations → GitHub**.
2. Open the connected repository and set **Sync direction** to two-way (GitBook
   calls it *GitHub → GitBook* on top of the existing book → GitHub).
3. Keep the branch on `main` and the root at `EzyUtilities`, matching
   `gitbook-docs.yaml`.

What the repository already guarantees for that direction:

- only `EzyUtilities/docs` is space content, so `mkdocs.yml`, `hooks/` and the
  workflow never travel into GitBook;
- `SUMMARY.md` is the table of contents on both sides, so the sidebar order is
  the same;
- images stay under `docs/.gitbook/assets` and keep their GitBook paths, and the
  build fails if a reference stops resolving;
- `site/` is ignored, so a build never lands in the space.

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve
```

The preview opens at <http://127.0.0.1:8000>. `mkdocs build --strict` treats a
broken link or a missing page as an error, which is what CI runs.

## One-time setup on GitHub

1. Repository **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Push to `main`; the workflow publishes to `https://ezypoly.github.io/EzySites/`.

## Editing

Pages live in `EzyUtilities/docs`; add a page to `nav` in `mkdocs.yml` to make it
appear in the sidebar. GitBook reads `SUMMARY.md` instead, so a new page belongs
in both files.
