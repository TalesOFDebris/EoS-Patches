"""Apply any .skypatch package to a PMD Explorers of Sky ROM via SkyTemple's Patcher."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from ndspy.rom import NintendoDSRom
from skytemple_files.common.impl_cfg import ImplementationType, change_implementation_type
from skytemple_files.common.util import get_ppmdu_config_for_rom
from skytemple_files.patch.patches import Patcher

DEFAULT_ARMIPS = r"C:\Program Files\SkyTemple\_internal\skytemple_files\_resources\armips.exe"
if Path(DEFAULT_ARMIPS).exists():
    os.environ.setdefault("SKYTEMPLE_ARMIPS_EXEC", DEFAULT_ARMIPS)


def parse_params(raw: list[str]) -> dict[str, int | str]:
    params: dict[str, int | str] = {}
    for item in raw:
        key, _, val = item.partition("=")
        if not key or not _:
            raise ValueError(f"Expected Key=Value parameter, got: {item!r}")
        try:
            params[key] = int(val, 0)
        except ValueError:
            params[key] = val
    return params


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path, help="Path to target .nds ROM")
    parser.add_argument("skypatch", type=Path, help="Path to .skypatch file")
    parser.add_argument("-p", "--param", action="append", default=[], help="Patch parameter as Key=Value")
    args = parser.parse_args()

    change_implementation_type(ImplementationType.NATIVE)
    rom = NintendoDSRom.fromFile(str(args.rom))
    cfg = get_ppmdu_config_for_rom(rom)
    patcher = Patcher(rom, cfg)
    handler = patcher.add_pkg(str(args.skypatch))
    patcher.apply(handler.name, parse_params(args.param) or None)
    rom.saveToFile(str(args.rom))
    print(f"[OK] Applied {handler.name} v{handler.version} to {args.rom}")


if __name__ == "__main__":
    main()
