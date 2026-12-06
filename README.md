# EoS-Patches

Custom ASM patches (`.skypatch`) for **Pokémon Mystery Dungeon: Explorers of Sky (US / `EoS_NA`)**.

## Patches
- **UncapHp**: Raises the Max HP cap from `999` up to `MaxHpCap` (default `9999`, max `32767`) for enemies, bosses, the player, and recruited allies, including 16-bit save serialization and 4-digit dungeon HUD layout. *(Requires `ExtraSpace`; start a fresh save after applying.)*

## Usage
- **SkyTemple UI**: Load `<PatchName>/<PatchName>.skypatch` in *ASM Patches*.
- **CLI**:
  ```powershell
  python tools/build_skypatch.py <PatchName>
  python tools/apply_skypatch.py <rom.nds> <PatchName>/<PatchName>.skypatch [-p Key=Value]
  ```
