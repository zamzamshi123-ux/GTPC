# A one-column macro's operand order shows only in which lines keep rows, and a ternary macro's arm order in its conditional move's condition code

Family: order

**Symptom:** a macro's operations all sit at its name's column
([11-23-0230](2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md)),
so no column shows which way round its body has a commutative `*` or `+`, or which way its compare and arms go. The
column test passes for every body you try. So it looks as if the body could be written either way.

**Try:** splice each candidate body into Android's file at every user with r15c. Then compare the set of lines that
carry rows with libGTASA's, as well as the columns.

- **Tail merging pins a commutative order (rsw10, #3917).** When two branches end in the same lerp shape, clang merges
  their tails, and the merged lines keep no rows. It does that only when the two products have their operands in the
  same order. Camera.cpp's track/move functions have an eased branch (`UNK_MACRO_51B850`) and a linear one
  (`UNK_MACRO_51A740`). libGTASA has rows on the x and y lines of both branches and none on either z: 16929/16930:27
  and 16935/16936:27 in `CCamera::ProcessVectorTrackLinear(float)` (50d350), and 16950/16951:26 and 16956/16957:26
  in `ProcessVectorMoveLinear(float)` (50d430). lds16's body for 51A740, `(a) + ((b) - (a)) * (t)`, kept rows on
  both z lines and lost the eased branch's y line. `(a) + (t) * ((b) - (a))` gives libGTASA's rows exactly, with no
  line-diff hunk. rsw10 changed it with the same bytes (Camera.cpp:146). Android's `#define` there came from PC-forms
  wave 26 (#2705), so it was no evidence of its own.
- **Elsewhere a commutative order ties (mbo, #3922).** mbo spliced every body variant of 33 function-like macros at
  every user: 2,730 jobs, 2,598 of them compiled (`~/.cache/gtasa-pc/fm/mbo/kit/mkvar.py`, `vcmp.py`). Only Camera's
  two lerps are pinned this way. In 51B850, `((b) - (a)) * E` loses the rows on 16930, 16935 and 16936.
  `E * ((b) - (a)) + (a)` gathers the linear rows onto the eased x line, and it keeps a row on `ProcessFOVLerp`'s
  written-out lerp, whose code libGTASA merges away. The current body stays, now with a comment (Camera.cpp:136). The
  ease's inner orders, DEGTORAD's and RADTODEG's constant-first variants, and the other placeholders tie at every
  user. DEGTORAD's divide-first body, `(x) / 180.0f * PI`, loses rows at two users and is worse at 48.
- **A two-operand ternary macro shows in rows (mbo).** If MIN's or MAX's compare is written the other way round (same
  select), 41 and 36 users get worse, and each loses rows at 4. With the arms swapped, 102 and 100 users get worse,
  losing rows at 5 and 7. No user got better. So our Maths.h:19-21 bodies, which are Android's
  Maths.h's (#129, which isn't circular), are row-confirmed. ABS's `0 > (a)` ties.
- **Where rows tie, the conditional move's condition code pins the order (mmx, #3928).** In
  `CAEVehicleAudioEntity::ProcessPlayerHeli` (4fe420), mbo's arms-swapped MIN fitted the ratio better. libGTASA's
  row 7230:16 is `vcmpe.f64 d16, d17` / `it gt` / `vmovgt.f64 d16, d17` (3b645c-3b6466), with d16 = the current
  frequency + 0.03 and d17 = `Frequency`. Row 7238:16 has `it lt` / `vmovlt` for the MAX. mmx's r15c splice of our
  `MIN(Frequency, m_CurrentRotorFrequency + 0.03)` and `MAX(...)` (AEVehicleAudioEntity.cpp:5317, 5324) gives those
  same instructions. The arms-swapped body gives `it lt` / `vmovlt` at the MIN instead. Its better ratio came from
  something else: it turned a PC-only second clamp into a `vmin`. Read which register the move overwrites and under
  which condition, and the arm order follows.

A Camera.cpp splice compiles with the prelude's `#ifndef` copies of the file's macros
(`~/.cache/gtasa-pc/fm/rsw10/kit/prelude-cam-rsw10.h`), not the file's own. So a body change needs the prelude
changed too, or the splice tests the old body. mbo's `mkvar.py` avoids that by adding `#undef M` and the variant's
`#define` at the prelude's end. DEGTORAD and RADTODEG have lived in Maths.h since #3908, and Android's files don't
include it, so a splice of a file whose Android twin doesn't define them needs the prelude's pair.
