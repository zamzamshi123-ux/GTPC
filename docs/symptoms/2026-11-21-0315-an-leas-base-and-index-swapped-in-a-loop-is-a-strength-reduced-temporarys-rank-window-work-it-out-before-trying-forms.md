# An lea's base and index swapped in a loop is a loop temporary's rank window: work it out before trying forms

Family: order

**Symptom:** one instruction (often 1 byte) differs inside a loop: `lea ecx, [ebx + esi]` where the original has
`[esi + ebx]`, or a store `mov [eax + esi + 4eh], bx` against `[esi + eax + 4eh]`. The rest of the function matches, and
removing a tagged count lever (a bracket, an invented local, a type) is what made it appear. Seen when lev and lev2 took
off levers in 2026-11-21's runs: CastShadowEntityXY (7086b0, #2735, +129a, any of 1703's four brackets gone but not all
four), SetBreakInfo (59d7f0, #2012, Android's `int32 triId`), ProcessColModels (4185c0, #2443's k as i with one of
#2344's brackets gone), and CalcGoToTaskType (66ebe0, #2264, already in
[11-13-1316](2026-11-13-1316-a-reference-local-for-a-pointer-member-is-the-extra-temporary-an-leas-base-wants.md)).

**Try:** read the address's `commute ... add` line in a logging compile (crN's kit:
`~/.cache/gtasa-pc/research/crN/bin/swaps.py A.log B.log FUNC` lists the lines whose sorted order changed). The base
register is the operand sorted first, so the lea follows [operand order](../decompiling.md#operand-order) exactly, and
the line gives the window the count has to land in. A toy loop copying a `CVector` into `p->Coors[C]` (crN's
`t/gen.py`) turns its lea from `[esi+ebx]` to `[ebx+esi]` when a fifth dead local fills the locals' pool and moves `p`
from `$31` (`03e0`) to `$544` (`4400`), above the loop temporary's `tv1071` (`0bc0`). The four functions:

- 7086b0: `add tv8447 3fc0 _pOurBunch$508 3f80` in the matching build (`pOurBunch->Coors[C] = pToList[C];`). The
  strength-reduced `C*12` must rank above `$508`, so its number has to be 255 to 1023 mod 1024. The four brackets put
  it at 8447 (255), the bottom edge of the window. With three, two or one of them it's tv8395, tv8343 or tv8291 (+84
  for the first bracket, +52 for each more), and with none tv8207 (15). With none, the clipping products at lines 1416,
  1445, 1526 and 1555 turn round too, as the straight-line temporary tv3735 drops a pool to tv3703: `(mul [tv]
  tv3703)` hashes to `fbb8`, above `(mul _Interp [tv])`'s `3e00`. That temporary must be 640 to 763 mod 1024 (+9 to
  +132), and the loop's -16 to -784 or +240 to +1008. So one shift for the whole function can't fix both. It would take
  a pool ahead of line 1416 and then 48 fewer nodes, or 208 more, between 1416 and the copy loop. The four brackets'
  columns are ruled out (3030's `-` at 29 and `.x` at 42), and no DWARF local or other form backed by the evidence gives
  such counts.
- 59d7f0: with `int32 triId` all of the function's `tv`s are 64 lower (two pools) than with `uint32`. Line 333's
  `add tv1262 3b80 [tv813+0] 4008` needs at least +19, and line 414's `add tv960 f000 [tv961+0] 4008` needs the `tv` at
  0 to 256 mod 1024. Together that's +64 to +320, in pool steps, and `uint32` gives +64.
- 4185c0: `add [tv2395+0] c008 tv3840 c000` at lines 2658-2660 (and 2791, 2792, 2863, 2876): a value read through a
  temporary pointer ranks `(n mod 4) * 4000h + 8`, so the late temporaries need +1 mod 4. In the matching build that
  comes from k's loop and #2344's two brackets.

A form is worth a try-func run only if it moves the deciding temporaries into the window. Check that first by comparing
the `tv` numbers of two logging compiles (seconds each), not by a build. Look for the count in a backed change: a DWARF
local or an inlined call libGTASA shows, or a getter where the text reads a member. None was found for these three
(crN, 2026-11-21).
