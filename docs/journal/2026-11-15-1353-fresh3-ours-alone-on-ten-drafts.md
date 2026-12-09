# 2026-11-15: line-diff's "ours alone" check on ten more close drafts (fresh3)

**Done.** I took ten drafts from `tools/rank-drafts.py --part Game` on 96c3bc557 that nobody had claimed in six hours
and that tonight's notes didn't already close as "no evidence": 554fe0, 45d060, 5f8900, 710d50, 46b460, 738b20,
5f1fa0, 4caae0, 4dfe30 and 436540. For each I ran `tools/line-diff.py` (through `line-diff-fixup.py`'s prelude)
first, then read the first difference against tonight's rules. None matches. Three have text changes that libGTASA's
rows back:

- 554fe0 `CRenderer::ScanWorld`: pVw is `RwCameraGetViewWindow(TheCamera.m_pRwCamera)`. Row 1275 has one column
  (a macro), and there's no Camera.h row, so it isn't the `RwCamera *` operator. Each frustumTri block with its
  ScanWorld call is in braces, one tab deeper. line-diff now has no hunk of ours alone, and the code is the same. The
  last gap is the gbCameraStill DotProduct's term order, worked out from the commute log as an exact requirement: in
  units of 32, each product ranks a + 2b (a the camera member's number, b oldCameraView's). Ours gives y 1024 + 2*62 =
  z 1026 + 2*61 > x 1027 + 2*48. The original's z, x, y needs oldCameraView.y numbered at or below 49 and below .z. It's
  PC-only code (no rows, no Android text), so no form there can be backed.
- 738b20 `CProjectileInfo::Update`: Android's `{ CVector vecTestPos = ...; ... }` block round the rest of the loop
  body, and the teargas arm's `float fx, fy, fz = 0.0f`, are back. The DWARF lists all four, and without them every line
  from the elasticity test down sat two characters short of libGTASA's columns. Similarity went from 0.818 to 0.888,
  and the hunks of ours alone from 84 to 32; the rest is PC's own heat-seeker code. The new locals are numbered, so the
  code moves: 2837 -> 2818 bytes, 18 -> 22 masked. Either local alone gives the same, and the braces alone change
  nothing. The static A/D alias rows follow the new block's name (`?HA` for `?GP`).
- 436540 `CCarCtrl::UpdateCarOnRails`: the time test is `((Int64)CTimer::GetTimeInMilliseconds()) >= (sum)`. That
  matches row 3024's column gaps (33, 57, 73), as Android's `((double)...)` does. PC needs the integer compare, and
  Android's double compiles to 1099 bytes under cl 13. The code is the same.

**Learned.**
- 738b20: libGTASA puts the teargas time test (847) and the random test (849) one character deeper than Android's
  text, and lines 840-846 have no rows. If that is a nesting level, it's the halving ch14 measured for
  GetRandomNumberInRange's out-of-line verdict. The rows can't tell a level from a character of text, though, and the
  mobile code has nothing between the type test and the time test.
- 5f8900, 46b460, 5f1fa0: line-diff has nothing of ours alone. What it flags is folded multi-line statements, Android's
  mobile-only lines (DOCK_CRANE's wanted-level reset), PC's statics where Android has 2.0f, and rows clang sank
  (1958's stores).
- 45d060, 710d50, 4caae0 and 4dfe30 have no Android code. Their notes already give the exact first difference
  (a block end, a capped region, colouring), and I found no new lever.

**Next.** 554fe0 needs a natural reason for oldCameraView's .y to be numbered in pass 1. That would be a read of the
field ahead of the dot product (symptom 2026-11-15-1339: a field's number comes from its first read). But the code
there is PC-only, so any such form would need a FAKEMATCH tag.
