"""Copy the GitBook asset folder into the built site.

The pages keep their GitBook image paths (``../.gitbook/assets/...``) so both
renderers agree. MkDocs skips dot-directories when it copies files, so the
folder is copied here after every build, for local previews and for CI alike.
"""

import shutil
from pathlib import Path


def on_post_build(config):
    source = Path(config["docs_dir"]) / ".gitbook" / "assets"
    target = Path(config["site_dir"]) / ".gitbook" / "assets"
    if not source.is_dir():
        return
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
