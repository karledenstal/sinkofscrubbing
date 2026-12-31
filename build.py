#!/usr/bin/env python3
"""Build a release ZIP for Sink of Scrubbing."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "dist"
OUTPUT_ZIP = OUTPUT_DIR / "SinkOfScrubbing.zip"
PACKAGE_ITEMS = (
    "meshes",
    "Scripts",
    "Sound",
    "textures",
    "BaseObjectSwapper",
    "SinkOfScrubbing.esp",
)


def main() -> None:
    missing = [item for item in PACKAGE_ITEMS if not (ROOT / item).exists()]
    if missing:
        raise SystemExit("Missing required release files: " + ", ".join(missing))

    OUTPUT_DIR.mkdir(exist_ok=True)
    with ZipFile(OUTPUT_ZIP, "w", compression=ZIP_DEFLATED) as archive:
        for item in PACKAGE_ITEMS:
            path = ROOT / item
            paths = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
            if path.is_dir():
                archive.writestr(f"{item}/", "")
            for file_path in paths:
                archive.write(file_path, file_path.relative_to(ROOT).as_posix())

    print(f"Created {OUTPUT_ZIP}")


if __name__ == "__main__":
    main()
