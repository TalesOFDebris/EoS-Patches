"""Package a patch's skypatch-src/ directory into <PatchName>/<PatchName>.skypatch."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_skypatch(patch_dir: Path) -> Path:
    src_dir = patch_dir / "skypatch-src"
    if not src_dir.is_dir():
        raise FileNotFoundError(f"Missing skypatch-src directory: {src_dir}")

    out_path = patch_dir / f"{patch_dir.name}.skypatch"
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(src_dir.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, file_path.relative_to(src_dir).as_posix())
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("patch", help="Patch directory name or path (e.g. UncapHp)")
    args = parser.parse_args()

    candidate = Path(args.patch)
    patch_dir = candidate if candidate.is_dir() else (ROOT / args.patch)
    out_path = build_skypatch(patch_dir.resolve())
    print(f"[OK] Built {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
