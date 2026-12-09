# 2026-11-11: 4cc970 is `_rxD3D9VideoMemoryRasterListRestore`

## Done

- Relabelled 4cc970 (0x400) from `_D3D9DeviceReleaseVideoMemory_0` to `__rxD3D9VideoMemoryRasterListRestore`: the asm
  file and its seven callers (`007f7730`, `007f8160`, `007f8300`, `007f8640`, `007f8a90`, `007f8f20`, `007f99b0`),
  its `config/link.txt` line and its `config/functions.csv` name. The alias row that mapped the SDK name to the old
  label in `config/aliases/RenderWare/driver/d3d9/d3d9device.csv` is gone, as the label is the name now. The link
  is unchanged.
- The function walks `VideoMemoryRasters` and switches on each raster's type (`+0x20`, 6 cases), recreating its
  texture (device `+0x5c`), cube texture (`+0x64`), depth-stencil surface (`+0x74`, its format picked from
  D3DFMT_D15S1/D24S8/D24X4S4/D32 with the check at 4cbd80) or additional swap chain (`+0x34`), taking a camera's size
  from `GetClientRect`. That's the SDK's
  `_rxD3D9VideoMemoryRasterListRestore`, the counterpart of `_rxD3D9VideoMemoryRasterListRelease` at 4cb640.
- Its `config/functions.csv` unit stays `Game/ModelInfo/WeaponModelInfo.cpp`, like the rest of `4c9970`-`4cdddf`:
  that range is the game's own copy of d3d9raster.c, built with the game's flags in `src/Game/RwStuff/d3d9raster.c`
  ([#93's journal](2026-11-09-0710-weaponmodelinfo-rest.md)), not `src/RenderWare/driver/d3d9`.
- Matched `RwD3D9ChangeMultiSamplingLevels` (7f8a90), from rw9's lead: `RwD3D9EngineSetMultiSamplingLevels`
  `__forceinline`, and `oldPresent` declared ahead of the two saved levels (after them, cl gives the two levels each
  other's registers). Both are FAKEMATCH #1755.

## Next

- `_rxD3D9VideoMemoryRasterListRestore` itself: a draft in `src/Game/RwStuff/d3d9raster.c`.
