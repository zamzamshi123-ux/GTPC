# An implicit conversion sits where the converted expression starts, so conversions and widening loads are column anchors besides the operators

Family: order

**Symptom:** you want to know which way round the original wrote an operation, but its operator columns don't settle
it. The row may have one operator, or operators of one kind, so a swap leaves their order as it was. Or the swap that
the operator columns choose needs a second check. lds18 (#3904) ran an operator-order test over opo's 152 rows that
one length change also fits, and it decided none of them. In 108, a swap keeps the operator order. In the other 44,
the row has no two operator columns of a single kind to order (fused or mixed rows). The kit is
`~/.cache/gtasa-pc/fm/lds18/kit/altck.py`, with its output in `altck.txt`.

**Try:** read the conversion and load instructions at each column too
(`../gtasa-android/tools/lines.py ... --cols`). aud29 found these anchors while re-checking opo's (#3889) swaps (no
PR, `~/.cache/gtasa-pc/fm/aud29-result.txt`). Each row below was re-read for this file:

- **An implicit conversion is at the column where the converted expression starts.** It isn't at the operator's
  column.
  - `CStats::UpdateRespectStat` (PC 55bc50, libGTASA 41a678), row Stats.cpp:2187:
    - The `GetPercentageTagged` call (41a778) is at :26.
    - The integer multiply by 10 (`add.w r0, r0, r0, lsl #2` at 41a77c, `lsls` at 41a788) is at :24.
    - The int-to-float `vmov`/`vcvt.f32.s32` (41a78a, 41a790) is at :21.

    With one tab, `\tfloat Added_Tags = 10 * CTagManager::GetPercentageTagged();` puts `10` at 21, `*` at 24 and
    `CTagManager` at 26. So 21 is where the whole product starts, which is the value that gets converted. Ours is
    Stats.cpp:1526. Android writes `GetPercentageTagged() * 10`.
  - `CGlass::GeneratePanesForWindow` (libGTASA 5ac0f4), row glass.cpp:713:
    - `SideIndex`'s `vcvt.f32.u32` (5ac332) is at :22, where `SideIndex` starts.
    - The `vmul` (5ac33a) is at :32.
    - The `vdiv` (5ac342) is at :45.

    Ours is glass.cpp:445.
- **A load that widens its member can be at the base pointer's column.** In `BreakableStreamWrite` (PC 59cde0,
  libGTASA 450e70), row BreakObject.cpp:279 has the `lsls r2, r0, #0x5` of `sizeof(Name32_t) *` (450ef0) at :63. The
  `ldrh` of `numGroups` (450eec) is at :65. That is where `pInfo` starts after `* `, not where `numGroups` starts.
  `numGroups` is a `uint16` (BreakObject.h:26) widened for the multiply, so the `ldrh` also does the conversion and
  takes its column. A member load that doesn't widen anything stays at the member's name
  ([11-20-2353](2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through.md)). Here the `*` is at
  63 in both orders. The load after it is what puts `pInfo->numGroups` second, as ours has it
  (BreakObject.cpp:77-78). Android writes `pInfo->numGroups * sizeof(Name32_t)`.

So a conversion or a widening load gives the row one more column. It can place an operand where no operator column
does. Check the instruction there as well as the column. In `CStats::BuildStatLine` (PC 559230), row Stats.cpp:1534
has `inum1`'s int-to-float conversion (419d00), the 0.4536 load (419cf8) and the `vmul` (419d08) together at :45,
and the float-to-int `vcvt` (419d0c) at :43. No written-out product puts its multiply, its constant and its
conversion at one column: cvc (#3911) compiled `(Int32)(inum1 * 0.4536f)` (:42/:49/:43) and
`(Int32)(0.4536f * inum1)` (:42/:51/:53) with r15c, and only a one-column macro behind an int cast fits. So the row
can't show the product's order. PC's code (`fild`/`fmul`/`fstp qword`, 5593d4-5593e1) passes the float, so the int
conversion is mobile's, and Stats.cpp:1145 keeps Android's `inum1 * 0.4536f` with an RV note.
Extend the operator-order test with these anchors, and with fused multiply-adds, before going back to opo's 108
rows.

**An explicit cast is the same, and shows only as a shift (cvc, #3911).** cvc compiled test snippets with r15c and
libGTASA's flags (`~/.cache/gtasa-pc/fm/cvc/kit/oracle/oracle.py`) and read every instruction's line and column. An
int-to-float or float-to-int conversion sits at the start of the operand it converts, whether a cast is written or
not. `(Int32)(x * k)` puts the float-to-int at the inner `(`, `Int32(x * k)` puts it at `x`, and `(float)p->n` puts
it at `p`. No conversion ever takes the cast's own bracket. So the only trace a cast leaves is the shift it gives every
column after it on the line. The loads follow the same idea:

- `p->f` loads at the member name
  ([11-20-2353](2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through.md));
- a cast or converted operand loads at the operand's start (`(float)p->n` at `p`);
- an array element (`gArr[i]`, `p->arr[i]`) and a member of a global struct (`gS.v.z`) load at the base's start.

Every token of a macro, its argument's included, takes the macro name's column
([11-23-0230](2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md)),
so a conversion inside a macro is no anchor. And `w * 2.0f` is no multiply: clang makes it `vadd w, w` at the `*`'s
column, with `w`'s load at `w`. So the load's column, left or right of the `vadd`, shows the order that the operator
column alone can't.

cvc landed 15 statements in 9 files with these anchors, all with the same bytes. Each column's instructions now match
libGTASA's at the row's pinned offset. Some of them (re-read with `lines.py --cols` for this file; our lines as on main
2ce0a7146; dpos2's #3929, merged before this file, moved specialfx.cpp's from 1488):

| ours | function | change | libGTASA's row |
|---|---|---|---|
| Quaternion.cpp:42 | `CQuaternion::Get(RwV3d *, float *)` 59c230 | `ACos(w * 2.0f)` to `ACos(2.0f * w)` | 232: `vadd s0, s0, s0` (4504da) at :33, `w`'s `vldr` (4504d4) at :35, after it |
| script.cpp:3368 | `CTheScripts::Init` 468d50 | `= (float)RsGlobal.screenWidth` to `= RsGlobal.screenWidth` | 3467: `vstr` at :43, the `vldr` and `vcvt.f32.s32` at :45, right after `= ` |
| Ropes.cpp:222 | `CRope::UpdateWeightInRope` 5561b0 | `Diff * (float)(i - FixedAtNode)` to `Diff * (i - FixedAtNode)` | 383: the `subs` and `vcvt.f32.s32` at :34, the bracket; `FixedAtNode`'s `ldrb` at :39 |
| streaming.cpp:237 | `CStreaming::IsInitialised` 407600 | `return (bool)ms_bIsInitialised;` to `return ms_bIsInitialised;` | 457: `ldr`/`cmp`/`movne` at :9, right after `return ` |
| Transmission.cpp:33 | `cTransmission::InitGearRatios` 6d0460 | `1.0f / m_nNumberOfGears` to `1.0f / (float)m_nNumberOfGears` | 57: `vdiv` at :29, the `ldrb` and `vcvt.f32.u32` at :38, 7 (`(float)`) after the operand's start |
| specialfx.cpp:874 | `CBulletTraces::Render` 723c10 | `(float)lifeTime / (float)...` loses its first cast only | 1369: `lifeTime`'s `vcvt.f32.u32` at :22, `vdiv` at :31, `LifeTime`'s at :40 |

The rest are `CTaskComplexReactToAttack::CreateSubTask`'s two `(int)m_fDamage` (TaskAttack.cpp:3979/3981, rows
5069/5071) and the six `= (float)ScriptParams[n]` of CREATE_BIRDS in script11.cpp's `ProcessCommands2100To2199`.
cvc's table is in `~/.cache/gtasa-pc/fm/cvc-result.txt`.

On opo's 152 rows that one length change also fits, cvc compared the instructions column by column against each
candidate text (`kit/altdec.py`). Only Quaternion::Get was proven. In 117, the swap and ours with one other length both
explain every column. In 21 the swap is ruled out. The remaining 13 fit neither, don't compile or span lines. A `vmla`
or `vmls` needs no special case at this level, as each column's set of instructions carries it. Casts whose shift fits
more than one spelling stayed leads: PostEffects.cpp's `DrawQuadSetPixelUVs` (row 280, +8), zonecull.cpp's corner
lines (+6), fxEmitter.cpp's `m_zRot` and InteriorShop.cpp rows 161/207.

**An explicit cast's conversion is at its operand too (cpy, #3979).** r15c puts the conversion of `(T)x` at `x`'s
column, not at the cast's bracket. So a written-out cast moves every column after it right by its own length, and
libGTASA's columns show whether the cast was there. `CCamera::ImproveNearClip`'s row 17314 has the `vcvt.f32.s32` at
:25 and the `vdiv` at :28, which only `nearestDist = (float)nd / 100.0f;` gives, and `CTrain::SetTrainCruiseSpeed`'s
`vcvt.u32.f32` at 2579:34 rules its `(UInt8)` out. cpy's table of what each cast form costs, and its verdicts for the
fragile units' casts, are in
[11-23-2320](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md).
