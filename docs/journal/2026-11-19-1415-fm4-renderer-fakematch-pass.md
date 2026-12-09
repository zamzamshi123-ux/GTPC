# 2026-11-19: fm4, the Game/Renderer FAKEMATCH issues: StencilShadows' edge quad (#2611), two column fixes

**Done:** a pass over the 17 open FAKEMATCH cleanup issues whose tags are all in src/Game/Renderer. One tag goes and
two texts follow libGTASA's columns. The compact exe's bytes don't change.

- **#2611** (`BuildVehicleStencilShadowVolume` 70fae0 and `someShittyCrash_afterCarBlownUp` 710310, PC-only): the
  48-byte object in the edge loop is the edge's quad, `vec[0]`/`vec[1]` the two points and `vec[2]`/`vec[3]` the same
  points pushed away from the light. The old text had two separate `vecFar1`/`vecFar2` locals and left `vec[2]` and
  `vec[3]` unused. Both functions match with the quad (in either far order), so the issue's "a quad of four corners"
  is the form, and nothing in the array is unused now. The index order is kept (vec[2] from vec[0]).
- **#2244** (`CEntity::IsEntityOccluded` 71fae0), the tag stays. The fourth and sixth corners now use the
  `if (bVisible || !CalcScreenCoors(...) || ...)` form, as the second and third already did. libGTASA's rows decide
  it: their vTest lines are at the corner block's depth (1056:12/26, 1086:14/28) and the next row is CalcScreenCoors
  at 23 (1057) and 25 (1087). That is `if (bVisible || !CalcScreenCoors(` at that depth, the same as 1034:23 and
  1046:23. Android's `if (!bVisible) {` nesting would put it at 12. The bytes are the same either way.
- **#2206** (`CBrightLights::Render` 7241c0), the tag stays. The Alpha fade is Android's `(...) * 255.0f`. line-diff
  had it as the only hunk of ours alone apart from the tagged X line (1981: the last operator 30 columns further on).
  The bytes are the same.

**Measured, not fixed:**

- #2244: corner 1's lines are bVisible 1017, OnScreenCoors 1018, vTest 1021 and CalcScreenCoors 1023. Line 1022 has no
  row, and only corner 1 has such a gap. With corner 1 as Android's one `||` and `bVisible = false;` on that line, the
  function is 72 bytes off where it was 1055. bVisible gets a register, but its `xor bl, bl` comes after vTest's matrix
  product, where the original zeroes it before. The occluder lands in edi and the col model in ebx. Forms at 1019/1020
  or as the declaration, `bVisible ||` at the head of corner 1, `if (!bVisible) {` round it, and
  `bVisible = !A || !B || !C;` all stay at 1055 or 1003.
- #2834: with MaxDeltaX/Y at the DWARF's scope (17 bytes), adding the DWARF's dropped locals changes nothing. Tried
  `tex`, `useFullAlpha`, and `Brightness`/`Red`/`Green`/`Blue` = `pShadow->...` (unused), alone and together: still
  17. `isAdditive` costs code (1100 bytes). Using `Brightness` and the others in the three calls is 2464 off.
  Unused, the four locals alone break today's match (17 bytes).
- #2826 (`RenderStencilShadowVolumes` 710d50): the vertices set in a loop over a `CVector v[6]` are 804 bytes off.
- #2637: `return f.c & 1` / `f.d` / `(UInt8)(...) & 1` / a `UInt8` local / a ternary are all 4 bytes off. f.d set with
  the other flags is 75 bytes off.
- #2749: Android's current second half of ScanWorld (iLowestY, `&` loop tests, MIN/MAX) is 1764 bytes off. line-diff
  lists 18 hunks of ours alone there, which are PC forms the bytes chose.

Read only, as nothing new applied or someone measured them within 6 hours: #798, #1525, #2397, #2647, #2671 and #2732
(pad4 at 10:16), #2735, #2832, #2901, #2925.

**How:** scratchpad/fm4/kit/tv.py applies (old, new) variants to a source and runs try-func on the file.
