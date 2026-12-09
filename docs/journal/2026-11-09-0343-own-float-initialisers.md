# 2026-11-09: the files' own float initialisers (#383)

**Done:** the float-store static initialisers that aren't the shared header-constant blocks: 58 of the 70 found by the
feasibility pass, in seven units, each accepted by its `_$E[global]` key. AEVehicleAudioEntity.cpp (38) and
AEPedAudioEntity.cpp (11) work out a range for each pair of tuning values at startup, many more than Android names; the
missing ones are placeholders named after the addresses of their values (`unk_8cbc64`, `unk_b6ba30`). boat.cpp's
`fTimeMult` and Automobile.cpp's `vecTURBAR` were already defined and only needed accepting; TaskGoTo.cpp's
`g_PedIkDiffDot` and Shadows.cpp's `MAX_DISTANCE_PED_SHADOWS_SQR` are now defined as Android has them. The 853c60 block is
`handlingMgr.h`'s five alone, in Transmission.cpp (its own `.bss` and `.rdata` on both sides, and it already read the fifth
as `unk_c1cb54`), which now includes `handlingMgr.h`. Each unit was placed by its own data: the initialiser's operands or
result in the unit's `config/aliases`, and the unit's header block right before it.

**Learned:** cl folds an integer global into a reciprocal only in the first initialiser that divides by it
(docs/symptoms/2026-11-09-0343-the-first-initialiser-dividing-by-a-global-folds-it.md). The new initialisers moved two
guard words (TaskGoTo's `ControlSubTask` `$S13` to `$S15`, Shadows' `CastShadowEntityXY` `$S21` to `$S23`), re-pointed
with guards2.py.

**Left:** `850440` and `850460` (their constants are only read by `CCamera::Init`'s asm, which functions.csv files under
Init_overlay.cpp, and that file's header block isn't placed either); `84ca90`-`84cb10` (#1179) and `854310`-`854390`
(on `main`) were header blocks after all.
