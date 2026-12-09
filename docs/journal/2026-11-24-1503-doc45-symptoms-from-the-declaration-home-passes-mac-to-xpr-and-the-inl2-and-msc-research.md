# 2026-11-24: symptoms from the declaration-home passes (mac to xpr) and the inl2 and msc research (doc45)

**Done:** I wrote up our passes that gave copied declarations, macros and inlines their homes under the maintainer's
2026-11-24 rulings: mac #4071, aud45 #4074, c51 #4076, sti #4078, aud46 #4079, aud47 #4081, hom #4083, osw #4084 and
xpr #4086. I also wrote up two research passes that opened no PR, inl2 (cl 13's inliner) and msc (operand order), as
tools for the tags that are left. Almamu's own passes aren't documented here. The branch is main d759925c4,
fast-forwarded to d7b56e3c7 once xpr's #4086 landed.

Every line of ours I cite was read on d7b56e3c7. libGTASA's locals came from doc38's `bvloc.py` and the rows from
`lines.py --cols` (kit in `~/.cache/gtasa-pc/fm/doc45/kit/`). These were re-checked: pMat's R5 range, the
`bustedDWFOV2target` DIE before the formals, the three 2-player constants at 7701-7703, ProcessAnimGroups' `+` at
2247:58 and `-` at :72, and the CLAMP and SQR columns. I counted CMaths::Clamp's and CMaths::Sqr's inlined sites in
libGTASA with a new `inlusers.py` (1, and 31 in 17 functions), and checked inl2's weight formula and the two
PositionPedOutOfCollision weights against its logs.

The 2026-11-23 and 2026-11-24 symptom files' cites were moved from 89b215f55 to d7b56e3c7 with `repoint3.py`. That is
repoint2's mapping, applied only where the cited old line shares an identifier with the text around the cite, and
never right after "row", "libGTASA", "DWARF" or "Android". This mattered because ord5 to ord7 moved whole definitions.
That gave 92 cites, plus five by hand (specialfx's two PlaceMarker sums, AEVehicleAudioEntity's three `+=`, one
Events.cpp list). Two cites pinned to a named main were left as they were.

The framing file is
[giving a copy its home](../symptoms/2026-11-24-1445-giving-a-copied-declaration-macro-or-inline-its-home-what-to-check-at-each-step.md),
a checklist that links each of the others.

New files from the declaration-home passes (`2026-11-24-1405-`):

- macro brackets (floats): BoneNode's DEGTORAD variant, and weather's and Transmission's copies that went home.
- a file's own macro (calls): count libGTASA's inlined sites of the inline first (Camera's CLAMP, VisibilityPlugins'
  SQR).
- rpdbgerr.h with a per-folder rpplugin.h (tools). This corrects decompiling.md's RW row and 11-20-0345, which both
  say it can't be included.
- d3d9.h by relative path (tools): interfaces, pads, signedness, initguid.h and the precompiled rwcore.h.
- window math (tools): c51's two Camera windows written as inequalities, the backed payments, and xpr's no-room state.
- read the DWARF location (locals): aud46's pMat.
- stand-ins whose signature the bytes need (calls): CShadows, CHeli, `_RwD3DDevice`.
- a copy's signature drift (calls): hom's, osw's and xpr's cases, and a caller's local retyped.
- header order after a body leaves its class (calls): aud47's Main.cpp.
- a header free of windows.h (tools): `long` for HRESULT, and structs and unions by their tag.

From the research passes (`2026-11-24-1445-`):

- the inline verdict as a frequency threshold (calls): inl2's formula, the threshold, the raw-IL frequencies and the
  four issues.
- the call-result and DotPr numbering (order): msc's two rules for #2356 and #2739.

Extended: 11-22-1800 (forward declarations), with c51's WellBufferMe removal as a backed negative payment.

**Learned:**

- libGTASA's DWARF answers "is this a copy of the inline?" directly: one `DW_TAG_inlined_subroutine` per inlined call.
- A plain repoint over files whose definitions were reordered maps libGTASA row numbers too. It needs a check that
  the cited line is ours.
- The maintainer closed the FAKEMATCH campaign (#4088) while this pass ran. The remaining tags stay until a new form
  or new evidence turns up, and the checklist and the inl2 and msc files are written for that.

**Next:** whatever our passes land after #4086.
