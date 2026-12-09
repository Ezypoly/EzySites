# Publishing

The site is built with [MkDocs](https://www.mkdocs.org/) and the
[Material](https://squidfunk.github.io/mkdocs-material/) theme. It holds two
documentation spaces:

| Address | Source | Config |
| --- | --- | --- |
| `/` | `EzyUtilities/docs` (Ezy Utilities space) | `mkdocs.yml` |
| `/frame/` | `EzyDocumentation` (Ezy Frame space, a submodule) | `mkdocs.frame.yml` |

Both spaces keep their GitBook Markdown and image paths, so the same pages
render in GitBook and on the site.

## How it works

- `mkdocs.yml` builds the Ezy Utilities pages into `site/`.
- `mkdocs.frame.yml` builds the Ezy Frame pages straight from the submodule into
  `site/frame`, so the framework docs are authored in one repository only.
- `hooks/site_assets.py` copies `.gitbook/assets` into whichever site is being
  built, because MkDocs skips dot-directories. Pages keep their GitBook image
  paths, so both renderers find the same files.
- `.github/workflows/docs.yml` checks the submodule out, builds both spaces in
  that order and publishes `site/` to GitHub Pages.

The order matters: each build cleans its own output folder, and the frame build
targets a subfolder of the utilities output.

## Updating the frame pages

The pages live in the [Ezy-Documentation](https://github.com/Ezypoly/Ezy-Documentation)
repository. After GitBook writes there, pull the new commit into the submodule:

```bash
git submodule update --remote EzyDocumentation
git commit -am "Update frame documentation"
git push
```

CI then rebuilds the site. To change the sidebar order, edit `nav` in
`mkdocs.frame.yml`; it mirrors `SUMMARY.md` of the space.

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve                      # Ezy Utilities at http://127.0.0.1:8000
mkdocs serve -f mkdocs.frame.yml  # Ezy Frame at http://127.0.0.1:8000
```

`mkdocs build --strict` treats a broken link or a missing page as an error, which
is what CI runs.

## One-time setup on GitHub

1. Repository **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Push to `main`; the workflow publishes to `https://ezypoly.github.io/EzySites/`.

## Editing

Utilities pages live in `EzyUtilities/docs`; add a page to `nav` in `mkdocs.yml`
to make it appear in the sidebar. GitBook reads `SUMMARY.md` instead, so a new
page belongs in both files.
