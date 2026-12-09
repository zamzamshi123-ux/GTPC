# libGTASA's DWARF gives each inlined GetRandomNumberInRange its min and max, so a constant folded into min was added outside, and the add's row gives the form

Family: calls

**Symptom:** a `CGeneral::GetRandomNumberInRange` call could be written with the constant inside the range, as
`GetRandomNumberInRange(32, 64)`, or added outside it, as `32 + GetRandomNumberInRange(0, 32)` or `... + 32`. cl 13
gives all three the same bytes, and so does clang. Our text has one form and Android's often another.

**Try:** read what the original passed from libGTASA's DWARF, then read the add's row. libGTASA inlines both
overloads, and each inlined instance's `min` and `max` formal parameters carry a `DW_AT_const_value` (the int one) or a
constant location list (the float one), so `llvm-dwarfdump --name=<mangled> -c` or doc38's `bvloc.py` shows them
(rnd, #4049). The int overload ends in General.h:145's `\treturn (int32)(num * (max - min)) + min;`, whose `+ min`
is at :36 (gnr's order, in
[the casts file](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md)).
Each instance below was re-read:

- **A nonzero `min` is the call's own, and its add is inside the inline.** `CTaskSimpleDuck::RestartTask` (692390) has
  min 1000 and max 2500 on call line 1810, and its `add.w r0, r0, #0x3e8` is on general.h:145:36. So the call was
  `GetRandomNumberInRange(1000, 2500)`, which rnd wrote in place of our `GetRandomNumberInRange(0, 1500) + 1000`
  (TaskSecondary.cpp:1264). `CStreaming::StreamPedsForInterior` (40bbb0) has min -3 and max 3 on call line 6513, the add
  inside the inline, and the main-file subtract at 6513:36. acx (#4031) made ours `IndexHusband -
  CGeneral::GetRandomNumberInRange(-3, 3)`, Android's text (streaming.cpp:3688). The old `IndexHusband + 3 - ...(0, 6)`
  put a main-file `+` where libGTASA has the inline's.
- **`min` 0 where our call folds in a constant means the constant was added outside the call,** on a main-file row,
  and that row's column gives the order. `BreakObject_c::DoCollisionResponse` (59de40) has min 0 and max 32 on call
  line 1118, no add on general.h:145:36, and `adds r0, #0x20` at 1118:24 just before the store at 1118:19. That's
  `\t\t\tgroup->m_timer = 32 + `, so acx wrote `32 + CGeneral::GetRandomNumberInRange(0, 32)` (BreakObject.cpp:521).
  Ours had `(32, 64)`, and Android's `GetRandomNumberInRange(0, 32) + 32` puts the add at :70. rnd found four more
  this way:
  - `Interior_c::Shop_PlaceEdgeUnits` (599dc0): min 0, max 3, `adds r0, r1, #0x2` at 160:16, the line where `len`'s
    DIE is. Only `\tint32 len = 2 + ` reaches :16 (InteriorShop.cpp:76, which was `GetRandomNumberInRange(2, 5)`).
  - `WaterCreatureManager_c::GetRandomWaterCreatureId` (6e4040): min 0, max 2 on call line 639, `adds r0, #0x3` at
    639:24, which is the 13 columns of `WC_JELLYFISH1` after `\t\treturn `. It was
    `GetRandomNumberInRange(WC_JELLYFISH1, WC_TURTLE)` (WaterCreatures.cpp:401).
  - `CTaskSimplePlayHandSignalAnim::StartAnim` (61af60): min 0, max 5, `add.w r6, r0, #0x140` at 605:62, and the DWARF
    declares `randBodyAnimId` on 605. With `\tAnimationId randBodyAnimId = (AnimationId)(` in front, only
    `ANIM_HANDSIGNAL1 + ...` puts the `+` at :62. Ours had the call first, which puts it at :84 (TaskAnims.cpp:460).
  - `CTaskComplexUseAttractor::CreateNextSubTask` (632730) goes the other way: min 1 and max 51 on call line 3278,
    where ours was `GetRandomNumberInRange(0, 50)` and `iMoney = iRandom * 20 + 20` (TaskBasic.cpp:1441-1442). rnd's
    `(1, 51)` and `iRandom * 20` give `iRandom` no location, as libGTASA's DIE on 3278 has none, and put the iMoney
    line at one offset.

rnd paired all 795 calls in the 310 accepted cl 13 functions mapped to libGTASA. 727 pair one-to-one in DWARF line
order: 522 have the same constants as ours, 193 pass variables (which this can't read) and 12 differ. The other 68 are
in functions whose counts differ: clang's tail merges, mobile's edits, and one `MIN` that evaluates its argument twice.

**Inside a `MIN`/`MAX` argument the order can't be read.** `Interior_c::Office_PlaceEdgeDesks` (5995b0) has two
instances on call line 96, each min 0 and max 2, with `adds r0, #0x2` and `adds r5, r0, #0x2` both at 96:19, the
column of `\tint32 numDesks = MIN(`. So the original added the 2 outside the call, inside MIN, which expanded it twice.
Every row of a macro argument takes the macro's column, so `2 + ...(0, 2)` and `...(0, 2) + 2` give the same r15c rows
and the same cl 13 bytes, and ours, `MIN(maxDesks, CGeneral::GetRandomNumberInRange(2, 4))` (InteriorOffice.cpp:200),
is left as it is ([the MIN/MAX columns](2026-11-23-1012-libgtasas-columns-tell-a-min-max-macro-from-an-inline-cmaths-call-or-a-written-out-ternary-and-cl-13-gave-the-inline-the-macros-bytes-at-fourteen-sites.md)).

All of these are plain, readable forms, so under the maintainer's 2026-11-24 "Readable is enough" ruling
([CONTRIBUTING.md](../../CONTRIBUTING.md)) none of them is a tag either way. The DWARF just says which one the
original wrote. Leads that stay: `BreakObject_c::SetBreakInfo` (59d7f0) has min 0 and max 32 with its `+ 256` at 800:46,
20 columns after the store's `=` at :23, so the constant came first under a 20-character spelling nothing names (and
its splice isn't byte-identical); `GeneratePlateText` has min 0 in all seven calls, with the add and store on the next
line. rnd's scanner is `~/.cache/gtasa-pc/fm/rnd/scan/` (`dwinl.py`, `pair.py`), and its table is
`~/.cache/gtasa-pc/fm/rnd-result.txt`. All six statements above changed with the same bytes.
