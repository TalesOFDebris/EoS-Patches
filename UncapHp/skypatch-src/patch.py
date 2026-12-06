from __future__ import annotations

from collections.abc import Callable
from ndspy.rom import NintendoDSRom
from skytemple_files.common.ppmdu_config.data import GAME_REGION_US, GAME_VERSION_EOS, Pmd2Data
from skytemple_files.common.util import read_u32
from skytemple_files.patch.category import PatchCategory
from skytemple_files.patch.handler.abstract import AbstractPatchHandler, DependantPatch

ARM9_RAM_START = 0x02000000
TEAM_MEMBER_SAVE_HP_BITS_OFFSET = 0x020596BC - ARM9_RAM_START
TEAM_SUMMARY_HP_CAP_OFFSET = 0x0205B004 - ARM9_RAM_START
OV29_RAM_START = 0x022DC240
SPAWN_MONSTER_HP_CAP_OFFSET = 0x022FD310 - OV29_RAM_START
VANILLA_HP_CAP = 999
MOV_R2_16_OPCODE = 0xE3A02010


class PatchHandler(AbstractPatchHandler, DependantPatch):
    @property
    def name(self) -> str:
        return "UncapHp"

    @property
    def description(self) -> str:
        return (
            "Raises max HP cap from 999 to MaxHpCap (default 9999) for dungeon enemies, bosses, "
            "the player, and recruited allies across arm9 (ModifyHpStat via overlay36 stub, "
            "CreateMonsterSummaryFromTeamMember, 16-bit CopyMonsterToStream/FromStream) and "
            "overlay29 (SpawnMonster, LevelUp/Down, HUD/top-screen status, healing, and HP-scaling moves). "
            "Requires ExtraSpace; widens monster save bitstream from 10 to 16 bits for max_hp."
        )

    @property
    def author(self) -> str:
        return "SkempleProject"

    @property
    def version(self) -> str:
        return "2.1.0"

    def depends_on(self) -> list[str]:
        return ["ExtraSpace"]

    @property
    def category(self) -> PatchCategory:
        return PatchCategory.IMPROVEMENT_TWEAK

    def is_applied(self, rom: NintendoDSRom, config: Pmd2Data) -> bool:
        if config.game_version == GAME_VERSION_EOS and config.game_region == GAME_REGION_US:
            ov29 = rom.loadArm9Overlays([29])[29].data
            return (
                read_u32(ov29, SPAWN_MONSTER_HP_CAP_OFFSET) > VANILLA_HP_CAP
                and read_u32(rom.arm9, TEAM_SUMMARY_HP_CAP_OFFSET) > VANILLA_HP_CAP
                and read_u32(rom.arm9, TEAM_MEMBER_SAVE_HP_BITS_OFFSET) == MOV_R2_16_OPCODE
            )
        raise NotImplementedError()

    def apply(self, apply: Callable[[], None], rom: NintendoDSRom, config: Pmd2Data) -> None:
        apply()

    def unapply(self, unapply: Callable[[], None], rom: NintendoDSRom, config: Pmd2Data) -> None:
        raise NotImplementedError()
