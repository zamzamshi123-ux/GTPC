# A parameter's location list says whether the original reassigned it, copied it, or only reused its register

Family: locals

**Symptom:** ours assigns to a parameter, or copies it into a local, and cl 13 gives the same bytes either way. So the
build can't say which the original did. libGTASA's DWARF has a list for each parameter and each local, and they don't
quite match our text's: a parameter's range ends early, a local starts in a parameter's register, or libGTASA has a
local we don't (or lacks one we have).

**Try:** read the parameter's list against the locals' first ranges, then splice our exact text, with the change, into
Android's file and compare every parameter's list and every local's name. pvl (#3975) and pvl2 (#3989) scanned every
mapped cl 13 function this way. Their kits are `~/.cache/gtasa-pc/fm/pvl/kit/` (`scan.py` sorts the cases, `sx.py`
splices with shims for PC-only spellings, `cmp.py` compares lists and names) and `~/.cache/gtasa-pc/fm/pvl2/kit/`
(`sx4.py`, `batch4.sh`, and `dies.py`, which prints libGTASA's DIE tree for an address). Every change below kept the
bytes, and each list was re-read:

- **A parameter's list that ends at the first call, while ours keeps it in the same register, was never reassigned.**
  The value after the join belongs to something else. In `CIplStore::SetIplsRequired` (404700), `areaCode` is R1 over
  [+0,+0x14) only, and the range ends as `FindPlayerPed` returns. The arms' right-hand sides are at 884:21 and 886:21,
  three tabs in, which is `entityAreaCode = ` (14 characters). `areaCode = ` would put them at :15. The later test
  `else if(entityAreaCode == CGame::currArea)` has its compare at 893:10 and the `CGame::currArea` load at :28. So the
  arms assign the file's `entityAreaCode`, the default arm is `else entityAreaCode = areaCode;`, and the tests read
  `entityAreaCode` (IplStore.cpp:642-661). The splice gives the lists, the DIE set and every row but the closing
  brace.
- **A local whose first range starts inside a parameter's entry range, in the same register, is a copy of it.**
  `atomicConvertToTLcb` (734c60) has `pData` R1 over [+0,+0x1a) and `pretval` (DIE 878, two lines after the function's
  876) R1 from +4. So the first statement is `bool *pretval = (bool *)pData;` (handy.cpp:311), and the same goes for
  `atomicConvertToTScb` (734ce0, handy.cpp:331). `SetCarPlateMatCB` (6fe060) has `pText` (385) R1 from +8 inside
  `pData`'s [+0,+0xc), and both then move to R5: `char *pText = (char *)pData;` (CustomCarPlateMgr.cpp:543).
  `CCrime::ReportCrime` (532010) has `pPlayerPed` (20) R2 from +0xa inside `pCommitedby`'s [+0,+0xc), so it's set
  from `pCommitedby` at its declaration (Crime.cpp:32). Before that ours had no location for it.
  `cHandlingDataMgr::FindExactWord` (6f4f30) has `ptrArray` (282) R2 from +0xa inside `szArray`'s [+0,+0x16), so
  `char *ptrArray = szArray;` walks the copy and `szArray` is never reassigned. Its `index` and `len` (both 281) are
  const 0 from +0x28, the loop's head, and the declarations follow the DWARF's order: `bfound` 280, `index` and `len`
  281, `ptrArray` 282, `szKeyword` 283 (handlingMgr.cpp:49-52).
- **A local that starts exactly where a parameter's range ends, in the same register, is register reuse, not a copy.**
  `freeAlignPC` (72f5c0) has `pMem` R0 over [+0,+4) and `pAddr` R0 over [+4,+8), and
  `CVisibilityPlugins::GetClumpModelInfo` (732ac0) has `pClump` R0 over [+0,+4) and `pFrame` R0 over [+4,+0xc).
  Neither changed.
- **A local with exactly the parameter's list, never modified, is a plain copy `T l = p;`.**
  `CDamageManager::SetLightStatus` (6c2100) has `Status` and `lStatus` both R2 over [+0,+0xc). The shift's row is
  128:23 and the `|=` is at :11, which is `\tm_Lights |= (lStatus << Shift);`: `Status` would put the `<<` at :22. So
  `uint32 lStatus = Status;` and `(lStatus << Shift)` (DamageMgr.cpp:72-80), and `SetPanelStatus` (6c2150) the same.
  `SetAeroplaneCompStatus` (6c22d0) also has `nCompIndex`, with no location, and the shift's row 278:27 is the `*` of
  `\tuint8 Shift = nCompIndex * 2;`. So `uint8 nCompIndex = CompID - 12;` went in ahead of it, in the DWARF's order
  (DamageMgr.cpp:192-201).
- **A parameter that keeps its register while a DWARF local holds the computed value wasn't reassigned.**
  `CDamageManager::ApplyDamage` (6c24b0) has `fImpact` in R3 over the whole function, and `fDamageValue` (452) in D0
  from +0x70. The rows are 452:31 (`float fDamageValue = fImpact *`, the `vmul`), 455:16 (the `*=` of `0.6f`), and
  458:6 and :19 (the test of `fDamageValue >`). Ours had multiplied `fImpact` itself. It's now `float fDamageValue =
  fImpact * G_aComponentDamage[ComponentGroup];` and the rest use the local (DamageMgr.cpp:298-303).
- **A parameter with constant ranges is assigned itself.** `CFont::RemapCharacterWithoutGraphic` (719650) has
  `Character` const 0x40 over [+2,+8) and const 0 over [+8,+0x10), and libGTASA has no local `c`. So the arms assign
  `Character` and return it (font.cpp:925-932).

Two things don't count as evidence. r15c gives no DIE for a swap's `temp` in an if-block with no code of its own,
because the block is dropped, so its absence in libGTASA shows nothing (`IsVecIn3dAngledArea`). And pvl's leads where
libGTASA sets a parameter to a constant our text never assigns (`Office_PlaceDesk`'s `lShape`, `UnderWaterRipple`'s
`strength`, `RenderOneXLUSprite_Rotate_Aspect`'s `RecipZ`) are probably mobile's edits. They weren't changed.

pvl2 also gave `CRenderer::RequestObjectsInFrustum` (555960) the DWARF's unused `uint32 camMode;` (2513, no location,
after the parameters, so not a static) with a note (Renderer.cpp:1287). Names swapped between two locals show as two
lists crossing over
([11-23-1635](2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md)).
A local that holds a sum before an inlined `Sqrt` is
[11-23-2320](2026-11-23-2320-a-local-whose-range-starts-on-a-sum-just-before-an-inlined-sqrt-is-assigned-the-sum-and-then-its-root.md).
The leads left are `CKeyGen::GetKey`'s `crc`/`data`, `DoPathSearch`, `PlayOneShotCollisionSound`,
`CMemoryHeap::Malloc`'s `index`, and `CamShake`, which waits for Camera.cpp's count room. They're in
`~/.cache/gtasa-pc/fm/pvl-result.txt` and `pvl2-result.txt`.

**A copy's range start places the copy only once the source has left its register (aud38, #3993).** While the source
stays in its entry register, a copy shares the range wherever it's written. In `atomicConvertToTLcb`, the copy placed
inside the arm (`pretval = (bool *)pData; *pretval = false;`) and the split `bool *pretval; pretval = ...;` both give
[+0x4,+0x1a) [+0x2c,+0x34) and the same 52 bytes. What places `pretval` is its DIE's line, two below the parameters'
(878 against 876), so the initialiser is the plain reading, not a proven one. The other way, a copy written late,
after calls, can lose its location altogether: `CCrime::ReportCrime`'s old later copy of `pCommitedby` gave
`pPlayerPed` none. So a range that's there does rule out a copy that late.
