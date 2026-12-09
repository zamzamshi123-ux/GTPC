# protCheck.cpp's header constants come out in the original's order only without the precompiled header

Family: data

**Symptom:**
- **The original's layout.** protCheck.cpp's `.bss` in the original (c8cdbc-c8cf68) has its six Camera.h and
  handlingMgr.h constants ahead of `trapDisplay` and `triggerDisplay`, in this order:
  `GAME_ACCELERATION_CONST` (c8cdcc), `MIN_HORIZONTAL_ACCEL`, `HEADER_CONST_1_50`, `HEADER_CONST_100_3_6`,
  `GAME_VELOCITY_CONST`, `G_fGravity` (c8cde0).
- **Under the precompiled header**, as build.py compiles it, bss-order.py gives the usual order: the arrays first, then
  `MIN_HORIZONTAL_ACCEL`, `HEADER_CONST_1_50`, `HEADER_CONST_100_3_6`, `GAME_ACCELERATION_CONST`, `G_fGravity`,
  `GAME_VELOCITY_CONST`.
- **Without it** (`bss-order.py --no-pch`), the six come out exactly in the original's order, still after the arrays.
- **Elsewhere:** cover.cpp's constants come out in the original's order only with the precompiled header.

**Try:** take protCheck.cpp (the SecuROM display file) as a lead that the original compiled it without the precompiled
header. A per-file flag isn't the fix (no per-file flags), and where the arrays and the 0x10 bytes at c8cdbc go is
still open. Libgtasa's unit also defines Android's 32 `g_protCheck_*` dwords, the 0x80 bytes after `triggerDisplay`.
Also, `bss-order.py` on a C file of src/Game (d3d9raster.c) fails with C1853 under the precompiled header, as the
header is C++; `--no-pch` works, and is how the build compiles C files.

**Re-checked (datE, 2026-11-21):** the 0x10 bytes at c8cdbc have no reader: CWeaponInfo::Initialise's `cmp eax,
0xc8cdbc` is the end of its `aWeaponInfo` loop. `trapDisplay`'s 8-alignment (4 bytes of padding at c8cde4) means the
constants can't open an 8-aligned section that also holds the arrays at c8cdcc: either protCheck.cpp has 4 or 12 bytes
of its own ahead of them (from c8cdc8 or c8cdc0), or the constants and the arrays are in two sections. The plain run,
`trapDisplay`, `triggerDisplay`, `g_protCheck_31`..`_00`, is libGTASA's definitions in exact reverse, which is the
precompiled header's layout, so only the constants point to a build without it. Details are in
[2026-11-21-0215](../journal/2026-11-21-0215-datE-native-id-custompipelinescommon-data.md).

**Moved (crV):** the six (855e40-855ee0, 872ea4, c8cdcc-c8cde0) are now event.cpp's rows. event.cpp reads Camera.h
for `TheCamera.Cams[...]`, so it must own a `MIN_HORIZONTAL_ACCEL` block, and the exe has no other slot for one between
WeaponInfo.cpp's initialisers and these. protCheck.cpp now reads neither header, as in Android's. The `.bss` order (the
no-PCH one) is still open
([11-21-1223](2026-11-21-1223-header-constant-initialisers-follow-the-units-read-order-and-every-unit-that-reads-camera-h-has-one.md)).
