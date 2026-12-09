# cl 13 and VC6 sort a simple commutative pair themselves, so libGTASA's operator columns choose its written order and the swap needs no tag

Family: order

**Symptom:** a matched `+`, `*` or `==` has its operands the other way round from libGTASA's row. The operator's column
and its operands' columns fit the statement only with the two operands swapped. For example, ours had
`prtPtr->m_pos.x += deltaTime * prtPtr->m_vel.x;`, and row fxEmitter.cpp:1762 has the `m_vel.x` load at :35 and the
`vmul` at :37, where our text at the same indentation puts them at :47 and :31. You don't know whether the swap
risks PC's bytes, or whether the original's order would need a `FAKEMATCH (#3818)` tag. Or an open tag says its
invented part is an operand order.

**Try:** swap to the order the columns give. cl 13 sorts a commutative operation's operands by rank
([Operand order](../decompiling.md#operand-order)), so it, not the text, chooses the order of a simple pair. opo
(#3889) swapped 118 statements in 68 functions of 40 files (80 `*`, 35 `+` and 3 `==`, x87 float multiplies and adds
among them), and whole-file try-func gave the same bytes for every one. A non-commutative edit in the same functions
does show a difference, so the check works. So libGTASA's rows alone choose a simple pair's order, and writing it
their way is never a #3818 case. Some of the swaps:

- `FxEmitterBP_c::UpdateParticle` (4a21d0): `prtPtr->m_vel.x * deltaTime` (fxEmitter.cpp:415-417), from the row above.
- `CTaskComplexDie::CreateFirstSubTask` (6302d0): `WEAPONTYPE_DROWNING == m_eMeansOfDeath` (TaskBasic.cpp:509). In row
  TaskBasic.cpp:918, the `m_eMeansOfDeath` load is at :29 and the `cmp` at :45.

opo accepted a swap only when the moved columns equalled libGTASA's at the function's pinned offset (the most common
offset of its fitting lines with the same indentation) and ours fitted at no offset. It confirmed each swap with an r15c
splice. It didn't use 152 rows where one length change (another name or spacing) explains the columns just as well,
nor the rows whose offset isn't pinned. The kit is in `~/.cache/gtasa-pc/fm/opo/kit/`: `opscan.py` scans, `verify.py`
splices and `insck.py` prints libGTASA's instructions per column. None of those 152 has landed since. lds18's
operator-order test (#3904) can't separate them, and the conversion and load columns are the next thing to read
([11-23-0656](2026-11-23-0656-an-implicit-conversion-sits-where-the-converted-expression-starts-so-conversions-and-widening-loads-are-column-anchors-besides-the-operators.md)).

opo's scan also skipped rows whose only column on the right-hand side is the operator's, but such a column still
gives the order. In `CBirds::CreateNumberOfBirds` (711ef0), the pigeon colour rows birds.cpp:1030 and 1031 have:

- the chained stores at the three `=` columns (16/27/38 and 20/35/50);
- one `orr r0, r0, #0x80` (59d892, 59d8a6) at :44 and :56.

Those `orr` columns are where the right-hand side starts plus 4, the operator of `128 + (`. Ours had
`(CGeneral::GetRandomNumber() & 127) + 128`, which puts the `+` about 40 columns later. The lines are now
`128 + (CGeneral::GetRandomNumber() & 127)` (birds.cpp:120-121, aud29's lead, landed by lds18), with the same bytes.
The "PC: 128 to 255" note stays.

Read the instruction at each column, not just the column set:

- **A row's columns can fit two different swaps.** In `mult * 10.0f + 0.75f` (`CVehicle::DoBoatSplashes`, 6dd130),
  swapping the `*`'s operands or the `+`'s moves one column to the same place. Row Vehicle.cpp:5397 has the `vadd`
  (589e6e) at :24 and the `vmul` (589e5e) at :31. The `+` comes first, so the line is `0.75f + mult * 10.0f`
  (Vehicle.cpp:3711). `CShadows::AffectColourWithLighting` (707850) is the same case. Row Shadows.cpp:4788 has the
  `vadd` at :31 and the `vmul` at :54, which gives `0.4f + dayNightLightingMult * 0.6f` (Shadows.cpp:2345). Row 4791
  (`vadd` at :27, `vmul` at :46) gives Shadows.cpp:2342 the same way. `../gtasa-android/tools/lines.py ... --cols`
  gives the instruction at each column.
- **clang turns `2.0f * x` into `x + x`.** Row WeaponEffects.cpp:541 of `CWeaponEffects::Render` (742cf0) has
  `vadd.f32 s2, s0, s0` (5e349c) at :29, the `*` column of `2.0f * gCrossHair[C].m_fScale` (WeaponEffects.cpp:340). A
  `vadd` at a `*` column is that multiply, not an addition.

**VC6 too, and a three-term sum (oprt, #3897).** oprt re-tested 13 tags whose invented part looked like an
operand order:

- VC6 sorts a single `+`/`*` pair by rank as well. Swapping product operands, adjacent terms or volatile products
  never changed a byte in `bacamera.c`'s view matrices (#2291) or in `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410,
  #2799). oprt's trials for #2762 were in that function too; aud30 re-ran them in #2762's own
  `_rpD3D9SkinGenericMatrixBlend` (7c9da0): one or all of D3D9SKINPOINTY's products with their operands swapped,
  D3D9SKINNORMALY's products swapped, or its first two terms swapped, all give the same bytes. Dropping the bracket
  round POINTY's first product is 90 bytes off. In VC6 tags, too, the written order is never the invented part. The
  brackets (paren nodes) and the volatile reads (ranks) are ([VC6's operand order](../decompiling.md#vc6s-operand-order)).
- Under cl 13 a three-term float sum of plain locals' members is free in term order as well, and so is a bracket round
  the whole sum. `CRope::Update` (557530, #454) gives the same bytes with its `DotPr` written y x z, x y z or z x y,
  with either operand of each product first. #3897 writes it as DotProduct's own body, `Diff.x * WeightSpeed.x +
  Diff.y * WeightSpeed.y + Diff.z * WeightSpeed.z` (Ropes.cpp:682), which drops the invented y-first
  order. A bracket round two of the terms changes the result, and so does the same sum through the inlined
  `DotProduct`, in either argument order. Either one is 11 bytes off at +8b9, with the last two terms the other way
  round, so the tag stays on "written out instead of called".
- The other tags keep their invented parts, none of which is a written order. They are grouping or paren nodes (#628,
  #2371, #2397, #3136), a bracket round a call's result (#3091), a temporary count (#2151), an SIB order set by
  temporary numbers (#2264) and a paren on a `-` (#2749).

Written order still matters in these cases, so try-func the whole file after every swap, as opo did:

- **Rank ties.** A tie keeps the incoming order, so a product of two members of one kind can depend on how it's written
  ([11-20-0048](2026-11-20-0048-a-products-member-load-columns-give-its-operand-order.md), IsPtInTriangle2D, 2 bytes).
  Operands first referred to in the expression itself are numbered left to right
  ([11-12-1732](2026-11-12-1732-cl13-what-orders-a-commutative-x87-ops-operands.md), rule 2).
- **Call operands.** A call ranks by its callee's declaration serial
  ([11-22-1441](2026-11-22-1441-a-calls-operand-rank-is-its-callees-declaration-serial-so-two-calls-to-one-function-move-together.md)).
  Inlined getters passed as an inline's arguments keep reference temporaries
  ([11-20-0048](2026-11-20-0048-a-dot-products-argument-order-only-matters-when-both-arguments-keep-a-reference-temporary.md)).
  So #3487's carctrl.cpp `operator+` and `CVehicle::ProcessBoatControl`'s `DotProduct` are still 8 and 25 bytes off in
  the DWARF's argument orders. Ropes' plain locals are the opposite case.
- **`&&` operands.** They aren't sorted, so swapping them changes the code
  ([11-23-0047](2026-11-23-0047-cl-13-gives-the-same-bytes-for-a-for-or-a-while-loop-head-and-for-swapped-independent-inline-setters-but-not-two-stores-to-one-object-or-swapped-and-operands.md)).
