# Publishing

The site is built with [MkDocs](https://www.mkdocs.org/) and the
[Material](https://squidfunk.github.io/mkdocs-material/) theme from the Markdown
in `EzyUtilities/docs`, so the pages keep working in GitBook and outside it.

## How it works

- `mkdocs.yml` holds the navigation, the theme and the Markdown extensions.
- `hooks/site_assets.py` copies `EzyUtilities/docs/.gitbook/assets` into the
  built site, because MkDocs skips dot-directories. The pages keep their
  GitBook image paths, so both renderers find the same files.
- `.github/workflows/docs.yml` builds the site on every push to `main` and
  publishes it to GitHub Pages.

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
