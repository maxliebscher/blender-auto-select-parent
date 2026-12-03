"""Build the installable Blender extension: python build.py."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import re


def build():
    root = Path(__file__).resolve().parent
    manifest = (root / "blender_manifest.toml").read_text(encoding="utf-8")
    version = re.search(r'^version = "([0-9]+\.[0-9]+\.[0-9]+)"$', manifest, re.MULTILINE)
    if version is None:
        raise ValueError("Missing semantic version in blender_manifest.toml")
    destination = root / "dist" / f"auto_select_parent-{version.group(1)}.zip"
    destination.parent.mkdir(exist_ok=True)
    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        for name in ("__init__.py", "blender_manifest.toml", "LICENSE"):
            archive.write(root / name, name)
    print(destination.name)
    return destination


if __name__ == "__main__":
    build()
