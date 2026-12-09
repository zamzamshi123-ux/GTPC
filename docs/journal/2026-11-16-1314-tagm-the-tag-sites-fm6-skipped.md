# 2026-11-16: tagm, the tag sites fm6 skipped, with every method together

**Scope:** what #2824 skipped: TaskPlayer, #2518's pads, and the PC-only code (replay.cpp, osw.cpp, StencilShadows,
RwCam, DrawPlayerInfo, the D3D9 driver and d3d9raster.c). Left out: Camera.cpp (cam3); Automobile.cpp, WaterLevel.cpp
and the audio files (getsw's sweep; getsw hadn't written its file list); #2824's and #2823's files. For each site I read
libGTASA's locals (block scopes, const-0 ranges, location lists), the inlined-call counts and the rows' columns, then
let the bytes choose between readings the columns allow.

**Tag removed:**

- `CWaterCannon::PushPeds` (7295e0, #2518): Android's `const CVector &vWaterSpeed`/`vWaterPos` (DWARF 373/374, no
  location) are declared in the hit block and passed to the event. They replace the unused local. The pushes take
  libGTASA's column orders (`k * (k * speed - move)` at 385/390, `fPush * speed` at 387/391). Through the reference,
  the pushes are 332 bytes off and the tests 405, so they read the array. The columns can't choose that spelling,
  because the constants' names are unknown.

**Narrowed:**

- `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530, #2193): the break-fight test's second read is Android's
  `GetWeaponLockOnTarget()`. That is s24's second matching subset, and libGTASA's 1118 has one inlined getter for the
  line. Six direct reads are left.
- `CTaskSimpleSwim::ProcessControlInput` (688a90, #2193): ten of the fourteen m_pPlayerData reads are now Android's
  `GetPlayerData()`, each alone and all together byte-exact. The first four, ahead of the 2-player dot product, are 12
  or 13 bytes off with any getter.

**Backed declarations, bytes and tags unchanged:**

- `CHeli::ProcessControl` (6c7050): pSearchLightTarget is declared in the search light's block (DWARF 210). With 0 to
  4 pads it still fails. The flags' const-0 ranges start at +0x70, ahead of the block, which backs their `= false`.
- `CPed::KillPedWithCar` (5f0360): the fScale statics are in the DWARF's order (741-744). Without the pad it's 4
  bytes off. bAffectsPed in its block is 7 bytes off with no pad and 3 with the pad.

**Read, nothing to change:** carctrl's 42a630 (its locals and blocks are already the DWARF's; padcheck's sweeps
stand), Pad.cpp's 53fa70 (PC only). replay.cpp has no CReplay in libGTASA. osw.cpp, StencilShadows, RwCam's texture
pools, the D3D9 RW driver, skin2 and d3d9raster.c are PC only. libGTASA has no CHud::DrawPlayerInfo. Every site and
verdict: nearmiss/tagm.txt.

**Learned:** see docs/symptoms/2026-11-16-1314. A pad's count can come from a DWARF local with no location, so list
those (references included) before accepting one. Getters after the order-sensitive statement are free.
