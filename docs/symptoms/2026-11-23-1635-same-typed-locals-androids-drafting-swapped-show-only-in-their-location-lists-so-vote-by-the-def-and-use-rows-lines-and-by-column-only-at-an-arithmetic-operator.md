# Same-typed locals Android's drafting swapped show only in their location lists, so vote by the def and use rows' lines, and by column only at an arithmetic operator

Family: locals

**Symptom:** two locals of one type each pair with a DIE by name, and the DIEs fit their declaration lines, blocks and
type. cl 13 gives the same bytes whichever name goes where, and Android's text has the same names in the same places.
Nothing in the text or the bytes shows that the two are the wrong way round. aud32 (#3932) found one such pair in
`CQuaternion::Slerp`
([11-23-1015](2026-11-23-1015-pair-a-local-with-a-differently-named-dwarf-local-by-declaration-line-block-type-and-the-use-rows-columns-and-rename-only-where-one-candidate-is-left.md)).

**Try:** read each DIE's role from its location list and the rows of the instructions in its ranges. rol (#3948) did
this for every accepted cl 13 function mapped to libGTASA: 9,438 functions, and 3,961 groups of two or more same-typed
locals in 2,141 of them. For each DIE, an instruction in one of its ranges that reads the register is a use. The
instruction that writes the register just before a range starts is the def. Map each of those rows to our statement
through the line-diff table, and note which of the group's names that statement holds. The checker reports Slerp's text
from before #3932 as a swap and today's as right. It found five swaps, and each was fixed with the same bytes. All five
are in Android's text too, so they came in with its drafting. Two of them show the method:

- `TidyUpModelInfo2` (53c440). `pAtomic` (DIE 2264) is R8 over [+0x30,+0x84). Row 2272:6 loads `[r8, #0x18]` from
  it, and 2273:22 stores to it, so it is the entity's RW object. `pLodAtomic` (2268) is R6 over [+0x2c,+0x86). Row
  2269:41's `ldr r5, [r6, #0x18]` reads its geometry, and 2274:24 stores to it, so it is the model info's atomic. Ours
  had the names the other way round (Game.cpp:618-629 now).
- `CEscalator::AddThisOne` (717970). `LengthB` (3048) is D2 over [+0x11e,+0x12a), and `LengthA` is D0 over
  [+0x122,+0x12e). Row 3073:37's `vdiv.f32 s4, s4, s6` divides LengthB by 0.4, and 3074:46's `vdiv.f32 s0, s0, s8`
  divides LengthA by 3.2. Row 3073's other columns also give its operand order: the `+ 1.0` at :27, and the conversion
  and store at :23 (the `=`). One tab in, that is `NumNormalStepsNeeded = 1 + LengthB / 0.4f;` (fluff.cpp:325). Ours
  had `LengthA / 0.4f + 1.0f`, which puts the `/` at :33 and the `+` at :40.

The other three were `CRunningScript::ScriptTaskPickUpObject`'s `pTask`/`pTaskSecond`, the three SET_*_HEADING
commands in `ProcessCommands300To399`, which now use `fHeading` (NewHeading's DIE has ranges only in the three
restart commands), and `CTaskSimpleFight::FightStrike`'s uses of `fTempDist` and `fSphereDist`. In FightStrike,
`fSphereDist` (1286) is constant 0 from +0x14, which fits our `= 0.0f`, and then D4. D4 is the `s8` that row 1382:15's
`vcmpe.f32 s8, s10` compares. `fTempDist` (1282) is D13 from +0x2fc, the `s26` that row 1349:56's `vadd.f32` writes.

Three things decide whether a vote counts:

- **Vote by line, not by column, except at an arithmetic operator next to exactly one name.** A compare or branch row
  sits at the condition's start or at its `||`/`&&`, not at the operands. The checker's first run flagged
  `TestVerticalLineBox`'s `MinZ`/`MaxZ` because its two compares are at :7 and :29, the condition's start and the `||`.
- **After `a = b;`, settle the pair by its def rows, not by counting uses.** clang can keep both values in one
  register, and then one DIE's list covers the other's uses. In `CBmx::CBmx` (6bf820), `pFrame` (63) and
  `pParentFrame` (64) are both R6 over [+0x7e,+0xb2) and [+0xd2,+0x108). In the loop, only `pFrame` has a range, so
  the DWARF can't say which name the original walked the parent chain with. That pair is undecidable, and so is
  `IsStoredPolyStillValidVerticalLine`'s `fVertex2B`/`fVertex3B`, whose six permutation cases share registers.
- **Parameters can't be swapped this way.** rol's `parchk.py` checked every function's parameters by ABI slot against
  libGTASA's `formal_parameter` order. 9,129 functions have the same names, 43 differ by name, and none has a name at
  another position.

The kit is in `~/.cache/gtasa-pc/fm/rol/kit/` (`rolchk.py`, `parchk.py`, and `show.py FN NAME...`, which prints a
DIE's ranges with each range's instructions, rows and use/def marks). About 185 groups the checker flagged weren't
reviewed. Most are copy-coalesced pairs, per-case script locals or merged loop indices. They are listed in
`~/.cache/gtasa-pc/fm/rol/out/flagged.txt`, and `rol-result.txt` names the strongest. `CCheat::AddToCheatString`'s
`i`/`j` are swapped against the DIEs, but libGTASA's body there is mobile's, so it was left as a lead.

**The leads, settled by def rows (rol2, #3961).** rol2 went through the flagged groups and the 103 AMBIG groups (two or
more DIEs with one name) and settled each one by its def rows: the call or expression that produces the value where
the DIE's register or slot range starts. Use counts weren't used. Six sites in four files were renamed, all with the
same bytes. Swapping same-typed function-scope locals cost no bytes in any of the six functions. Three things came out
of it:

- **A float in `DW_OP_regx D<n>` is `s<2n>`, and only that.** The other half of the d register holds another value.
  A float in the upper half is written `DW_OP_regx D<n>, DW_OP_bit_piece 0x20 0x20`, which is `s<2n+1>`.
  `DO_2D_RECTANGLES_COLLIDE` in `ProcessCommands1400To1499` (48eaa0) shows the plain form. `top1` and `bottom1` (DIE
  129) are D1 and D3, and `top2` and `bottom2` (130) are D2 and D0. Row 1564:22's `vsub.f64` is converted into `s2` on
  1564:10, where `top1`'s range starts, and row 1566:25's `vadd.f64` is converted into `s6`, where `bottom1`'s does.
  So the `t - h * 0.5` values are the tops and the `+` values the bottoms, and ours had them the other way round
  (script8.cpp:407-410). `CShadows::CastShadowEntityXY` shows both forms: `DeltaY` and `DeltaX` are plain D5 and D6,
  while `Distance` and `Interp` are `D2, DW_OP_bit_piece 0x20 0x20`. rol's checker had given a plain-D float the
  whole d register, so it counted every read and write of `s<2n+1>` as that DIE's too. Most of the float groups it
  flagged came from that, CastShadowEntityXY's `DeltaX`/`Interp` among them. With the checker fixed
  (`~/.cache/gtasa-pc/fm/rol2/kit/`, plus `view.py FN NAME...` for each range's def and use rows) they show no
  evidence, or point to their own names. aud35 (#3963) re-ran rol's five swaps with the fixed checker. Every float def
  and use sits on `s<2n>`, so none of the five rested on the wrong half.
- **A script command switch reuses its function-scope locals case by case, and the DIE says which one each case
  used.** In `ProcessCommands300To399` (47c100), `ActualIndex` and `BlipIndex` are both DIE 114. In
  ADD_HOSPITAL_RESTART and ADD_POLICE_RESTART, `ldr r4, [r0, #0x10]` (`ScriptParams[4]`) at 1728:18 and 1751:18 starts
  `ActualIndex`'s R4 range. That range runs to the calls on 1737 and 1760, and `BlipIndex` has no range in either
  command, so both now use `ActualIndex` (script2.cpp:252-272). In `ProcessCommands2000To2099` (472310), the
  `SCOPE_LOCAL` result goes into r5 (`mov r5, r0`, 1065:16), which is `pLocalVar`'s DIE (931). The `SCOPE_GLOBAL`
  result stays in r0, which is `pGlobalVar` (930). The loads sit at 1068:28 (`*pGlobalVar`) and 1068:43 (`*pLocalVar`),
  either side of the `cmp` at :40, so the compare is `*pGlobalVar == *pLocalVar` (script11.cpp:1536). The float
  command's row 1079 has the same layout, :28 and :54 either side of the `vcmp` at :51 (script11.cpp:1542).
  `ProcessCommands1400To1499`'s `temp_float` (DIE 104) starts at each `* 50.0f` product, for example the `vmul.f32` on
  1403:28. So GET_OBJECT_VELOCITY, GET_OBJECT_ROTATION_VELOCITY and GET_OBJECT_SPEED use `temp_float`, not
  `XComponent` or `fResult` (script8.cpp:317-322, 433-438, 479). aud36 (#3969) checked GET_OBJECT_VELOCITY's z
  store, which has no def row of its own. The z product (`vmul.f32 s0`, 1407:28) branches with `b.w` to a line-0
  `vstr s0, [r0, #8]` that it shares with GET_OBJECT_ROTATION_VELOCITY's z store, and that store lies inside
  `temp_float`'s own s0 range [+0x1a54,+0x1a68), whose def is the rotation command's product on 1605:27. The columns
  can't tell `temp_float` from `ZComponent`, as both names are 10 letters, so the z store follows the other two by
  consistency and the merged tail's range (script8.cpp:321, 437).
- **In `X = f(...)`, the call's column moves with the length of X.** That confirms a name the def row picked. In
  `ProcessCommands1500To1599` (490db0), the `CollectNextParameterWithoutIncreasingPC` call is on 5323:22 and its result
  starts `SequenceTaskID`'s range (DIE 4231). The `GetActualScriptThingIndex` call on the next line is at 5324:19,
  three columns to the left, which is `ActualIndex =` after `SequenceTaskID =`. In CLEAR_SEQUENCE_TASK, `mov r6, r0`
  on 5486:19 starts `ActualIndex`'s range, and CLEAR_ATTRACTOR's `ActualIndex =` has its call at the same column
  (5619:19). `SequenceTaskID =` would put it at :22 (script8.cpp:1462-1463, 1526). The line-diff table can be a line off
  around an edited statement, so read each def row's column against the statement instead of trusting the tool's
  vote.

`CClothes::LoadClothesFile` (5a7b30) shows the def rows on their own. The second word's `strtok` result (`mov r11,
r0`, 316:15) starts `pToken1`'s R11 range. The third's (`mov r5, r0`, 317:15) starts `pToken2`'s, and
CLOTHES_REPLACE's fourth (`str r0, [sp, #0x8]`, 329:16) starts `pToken3`'s, written `DW_OP_breg13 SP+8`. The fifth
is stored with `str r0, [sp]` on 330:16, and `pToken4`'s first entry starts right after that store, at +0x1c6. clang
wrote that entry as `DW_OP_reg13 SP`, the register form, and rol2 and aud36 (#3969) both reported no range for it. It
looks like the `[sp]` slot, so the def row gives `pToken4` directly. The fifth word couldn't be `pToken1` anyway,
because that still holds the live second word (clothes.cpp:189-200).

What stays undecidable: copy-coalesced pairs (`a = b;` leaves one register named after one of them, as with CBmx's
frames above), per-case script `const int`s that share one `ldrd` row, and merged sector loop indices. Three leads
weren't changed because mobile edited the function (ME): `CClouds::RenderBottomFromHeight`'s `Alpha`/`Alpha2`,
`ProcessDummyJet`'s and `ProcessPlayerJet`'s `fRatio`/`fSpinNorm`, and AddToCheatString's `i`/`j`. The table is in
`~/.cache/gtasa-pc/fm/rol2-result.txt`.

**Round 3: the fixed checker tree-wide (rol3, #3970).** rol3 re-ran rol2's fixed checker over all 9,438 mapped
functions, not only rol's and rol2's lists. It found one real float swap. In `CCamera::ImproveNearClip` (516b20), the
rounding tail used `furthestClip` where libGTASA uses `nearestDist`. `nearestDist` (DIE 17275) is D1 over
[+0x2de,+0x2e8), which runs into the `vmul.f32 s2, s2, s0` (`* 100.0f`) on 17312:16, and then D0 over [+0x2f6,+0x2fa),
the `vdiv.f32 s0` result on 17314:28 that `vmov r1, s0` passes to RwCameraSetNearClipPlane. `furthestClip` (17271) has
only [+0x2b2,+0x2c4) D1. That range starts after its product on 17271:56, covers the 17302:8 compare, and ends at
17304, where `vorr d1, d0, d0` overwrites d1. Row 17312:16 is `nearestDist *=` at three tabs, and `furthestClip *=`
would put the operator at :17. The rows go from the clamp (17308) straight to the `*=` (17312), with no line for
`furthestClip = nearestDist;`. So the tail now rounds `nearestDist` and that copy is gone (Camera.cpp:5441-5445). A
tab-indented splice of the exact landed text gives 1064/1064 bytes, `furthestClip`'s list exactly and `nearestDist`'s
tail exactly. The old text gave `furthestClip` three ranges and `nearestDist` no tail, and cl 13 gives the same bytes
for both.

rol3 left the divide tagged `FAKEMATCH (#3818)`. Row 17314 has the int-to-float conversion (`vcvt.f32.s32`) at :25 and
the `vdiv` at :28. `nearestDist = (float)nd / 100.0f;` gives exactly those columns under r15c, because the conversion
sits at its operand `nd`, not at the cast's bracket. `nearestDist = nd / 100.0f;` gives :18 and :21. In cl 13 the cast
cost Camera.cpp one symbol, and with no upward count room Process_DW_HeliChaseCam (51a740) was 4 bytes off at +0x430.
cpy (#3979) has since measured every cast form: each C-style or named cast costs its unit one symbol wherever it's
parsed, and a functional `T(x)` costs none
([11-23-2320](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md)).
cpy landed this cast, paid for by removing CHandShaker::Process's `(int32)`, which libGTASA's columns don't back, and
took the tag off (Camera.cpp:5139 on main f59f53209). Two leads are left in
this function. In libGTASA the loop's `nearestDist` moves from D0 [+0x26c,+0x2a6) to D3 [+0x2a6,+0x2c4), and no splice
reproduces that. And `nearestMinClipDist`'s DIE is on 17300, two lines above the 17302 test.

Everything else rol3 flagged was an artefact, of three kinds. Read each with `view.py` before renaming anything:

- **The line-diff table is a line off** around an edited statement, so a def or use lands on the neighbouring
  statement's local (`tPlus`/`beta`, `DiffX`/`DiffY`, `crw`/`crh`, `ScaleX`/`ShadowTravelX`).
- **The def vote takes a whole statement's target**, such as `fAdhesiveLimit *= ... * fImpulseMagnitudeA`, `ArgValue =
  ...[ArrayIndex]` or a loop's `i++`, so a local read inside the statement votes for the one assigned.
- **A read is scheduled onto a neighbour's row.** In `CShadows::RenderExtraPlayerShadows` (707fa0), `ShadowWidth` (DIE
  4184) is D1 over [+0x23e,+0x280). The one read in that range, `vmul.f32 s4, s2, s16`, sits on row 4191:53, which is
  the `ShadowPos.y -= ... * Displace` statement (Shadows.cpp:2245-2250), so the checker counted it as a `Displace` use.

The 38 groups that were new under the fixed checker, the float flags in rol2's functions that its result didn't name
(16 functions), and 129 hits of a new line-diff-free scan were all of these kinds, or else copy-coalesced pairs,
script-case constants or mobile's CSE. The scan, `dlx.py`, flags a DIE whose range starts on another same-typed local's
declaration row. Its outputs are in `~/.cache/gtasa-pc/fm/rol3/out/`, and the table is in
`~/.cache/gtasa-pc/fm/rol3-result.txt`.

**A swap seen as two crossed lists (pvl2, #3989).** pvl2's `cmp.py` compares each local's list in libGTASA with the
same local's in an r15c splice of ours. A name swap shows there as two lists that cross over: libGTASA's list for one
name is the splice's list for the other, and the other way round. `CCarCtrl::FindAngleToWeaveThroughTraffic` (4325c0)
had one. libGTASA's `nTop` (4083) starts at +0x112 in R0, from the `movge r0, r2` that clamps a cell to 119 on 4105:9,
and then lives at SP+28. `nBottom` (4083) starts at +0x12c in R4, from the `movle r4, r2` that clamps to 0 on 4103:12,
and then lives at SP+36. So `nBottom` is the `MAX(..., 0)` of `MinY` and `nTop` the `MIN(..., 119)` of `MaxY`, the other
way round from ours. The columns agree. One tab in, 4102:10, 4103:12, 4104:11 and 4105:9 are the macro's column after
`nLeft = `, `nBottom = `, `nRight = ` and `nTop = `. The splice with the two names swapped gives every list and the DIE
order, and cl 13 gives the same bytes. Only the names changed (carctrl.cpp:3001-3003), and crX's cwprobe kept
carctrl's fragile function at 0. The parameter rules from the same scan are in
[11-23-2320](2026-11-23-2320-a-parameters-location-list-says-whether-the-original-reassigned-it-copied-it-or-only-reused-its-register.md).

**More crossed lists (llx, #4013).** llx's `cross.py` (`~/.cache/gtasa-pc/fm/llx/kit/`) looks for pairs whose lists
cross between libGTASA and an exact splice of ours. Each landed with the same bytes:

- `nTop`/`nBottom` in six more functions with FindAngleToWeave's cell clamps: `CCarCtrl::ScanForPedDanger` (42ce40,
  carctrl.cpp:2309-2324) and `FindMaximumSpeedForThisCarInTraffic` (434400), `CGlass::HasGlassBeenShatteredAtCoors`
  (71cb70), `MarkSurroundingEntitiesForCollisionWithTrain` (6f6640), `CPed::DeadPedMakesTyresBloody` (6b4200) and
  `CAutomobile::RcbanditCheckHitWheels` (6b45e0). Only the uses swap; the declaration line stays.
- **A crossed pair can need its declaration renamed too.** `CCollision::ProcessVerticalLineTriangle` (4147e0) has
  its six vertex floats on one DIE line (5564) in the order `fVertex2B, fVertex3B, fVertex2A, fVertex3A, fVertex1B,
  fVertex1A` (re-read), with ours crossed between the 2 and 3 pairs. Renaming only the uses changed r15c's bytes,
  because the register choice follows the declaration order. Renaming the declaration as well, so it now reads 1, 2, 3
  (Collision.cpp:1123, and 1279 for `IsStoredPolyStillValidVerticalLine`), gives libGTASA's bytes and all four lists.
- **Between a zeroed accumulator and a by-reference output, the located one is the output.** In
  `FrameUpdateCallBackSkinned` (4d2b90), libGTASA's `quat` (625) and `vec` (624) live at SP+12 and SP+28, the locals
  `Update()` writes through, and `tempTrans` and `tempQuat` have no location (re-read). Ours had the names the other way
  round, so it's now a rename: the zero-initialised accumulators are `tempTrans` and `tempQuat`
  (AnimBlendUpdate.cpp:253-254, and the same in `FrameUpdateCallBackCompressedSkinned`). `CMonsterTruck::PreRender`
  (6c7de0) is the same kind: libGTASA's `wheelPosn` holds the list and `posn` none, so the two calls use `wheelPosn`.

`CWindModifiers::FindWindModifier` (72c950) crossed another way: libGTASA's `Factor` holds the range our `Mult` had
(D8 over [+0xda,+0xe8), then D7), and its `Mult` only the last random scale ([+0x12c,+0x138) in D0). The loop scales
`Factor` itself, `Factor *= 0.2f * HeightFactor;` with `*=` at :14 and `*` at :22, and dX and dY read `Factor`
(windmodifiers.cpp:61). `CPopulation::LoadPedGroups`' `pedsingroup` holds the ranges our `i` had, so the loop is `for
(; pedsingroup < 21; pedsingroup++)`. llx's table, with the leads (CustomCarPlateMgr's block-scoped `pName`, which
PC's bytes don't allow), is `~/.cache/gtasa-pc/fm/llx-result.txt`.
