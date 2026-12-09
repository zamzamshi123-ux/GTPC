# 2026-11-16: fm4, RenderWare's FAKEMATCH tags against the SDK headers, Android's text and libGTASA's rows

**Done:** went through the 41 `FAKEMATCH (#` sites under src/RenderWare (24 issues). 2 tags came off, both comments
only, as libGTASA's rows back the tagged form and the bytes are unchanged:

- `RwTextureCreate` (7f37c0, #1893): refCount's 1 is at 1914:27 and the filterAddressing/refCount pair's store at
  1916:35, so `refCount = 1;` comes first. Android's text swaps them (Almamu/gtasa-android-matching#2587, closed).
- `RtSlerpGetMatrix` (7ebf40, #1936): the rotate call's second line, 379, has the angle's load at 35 and the multiply at
  42, one column more than the bare product gives. The columns can't tell a `)` from a second space, but a space is
  the bare form, which VC6 compiles 7 instructions off, so the bracket is the original's (gtasa-android-matching#2591).

Tags: 2 removed (#1893 1, #1936 1), none added. Both issues are now empty.

**Tried, tags kept:**

- #563, `RpGeometryStreamRead` (74d190)'s stream copy: Android's text has eight RwMem statements there
  (`RwMemNative32`, `RwMemRealToFloat32`, `RwMemFloat32ToReal`), and the DWARF puts each `i` in a block of its own.
  The macros are empty on PC (`(_m)`), but each statement is VC6 inliner nodes. With Android's whole text and no copy the
  function is 0x5b3 bytes against 0x540, and with all but the morph target's three it's 0x59a. Twelve subsets match
  without the copy (any one of the surface properties', geom's, prelit's or triangles' statements alone, for example),
  but nothing says which of them the PC revision had, so the copy stays as the count's stand-in.
- #529, `SkinAtomicConstructor` (7c6a80): libGTASA's store is at 729:27, the `=` of `atomicData->hierarchy = NULL;`,
  and not at a memset call's column, so the memset isn't the original's text either. No other form was found.
- #2291 and #2486 (bacamera.c, an older revision in the exe): in libGTASA's CameraSync each RwV3dScale and
  RwV3dIncrementScaled line is at the macro's column (419, 430, 433), so the rows can't show brackets inside them, and
  the near plane's line is at the macro's column too.
- #2538: solo93's reading stands (`iospec->` reads with a `(RwInt32)` bound fit the columns, but give other registers).
- #2663 and #2045: the windows depend on how many symbols the SDK's internal headers put ahead of the file, which
  nothing on disk records (rwext's DWARF-order measurement still holds).
- No Android text or rows: the D3D9 driver and skin D3D9 sites (#2547, #2667, #2668, #2265, #2167, #2462, #1973, #2715,
  #2762, #2799, #1032, #1772). The SDK headers have no macro for any of their sums.
- Triaged "class A" by zsrv on 2026-11-14 and left for the maintainer (bytes-only arguments, not changed here): #563's
  vertex declaration copies, #821, #1032, #1772.

**Learned:** Android's RwMem statements are empty macros on PC, but each one is VC6 inliner nodes, so they can move a
caller's budget. Check them before blaming a budget gap on a copy or a pad.
