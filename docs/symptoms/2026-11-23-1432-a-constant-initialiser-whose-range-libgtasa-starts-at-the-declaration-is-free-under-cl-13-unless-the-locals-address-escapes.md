# A constant initialiser whose range libGTASA starts at the declaration is free under cl 13, unless the local's address escapes

Family: locals

**Symptom:** libGTASA's location list gives a local a constant (`DW_OP_constu k, DW_OP_stack_value`) from an offset
near the top of its block. Android's text has `T x = k;`, and ours declares the local bare and assigns it later, or
never assigns that constant at all.

**Try:** add the initialiser, after the two checks below, and keep it only where whole-file try-func is identical. cro
(#3944) scanned every local with a constant location entry in a matched function: 3,482 locals in 1,668 functions. It
compiled all 269 of Android's units with r15c and compared each local's constant entries with libGTASA's. Android's
text gives the same entries for 2,832 of them and different ones for 817. cro added `= k` in 14 functions, all with
the same bytes. These include `CAESoundManager::Service`'s `ContenderSoundVolume` (AESoundManager.cpp:565),
`CTimeCycle::CalcColoursForPoint`'s `AmbientMult = 1.0f` (TimeCycle.cpp:841),
`CEntryExit::GenerateAmbientPeds`' `PedsToSpawn = 5` (entryexits.cpp:1021), `C_PcSave::PopulateSlotInfo`'s `FileHandle`
(PCSave.cpp:75) and `CTaskSimpleSwim::ProcessControlInput`'s `fReturnRate = 0.95f` (TaskPlayer.cpp:1663). cl 13 drops
a constant store that nothing reads, as long as the local's address doesn't escape.

- **Check the program point first.** The initialiser starts the range at libGTASA's offset only when the declaration
  sits where the DIE's `decl_line` puts it. In `CCam::Process_M16_1stPerson` (5105c0), `StickBetaOffset` and
  `StickAlphaOffset` are DIEs 5905 and 5906, right after `MaxRotationDown` (5904). All three are constant from +0x2a.
  Ours declared the two offsets about 140 lines further down. cro moved them up behind `MaxRotationDown` with `= 0.0f`
  (Camera.cpp:1935-1936).
- **An escaping address keeps the store, so PC's bytes can rule the initialiser out.** In
  `CFileLoader::LoadVehicleObject` (5b6f30), `wheelId` is constant 0 from +0x12, and `wheelScale` and `wheelScaleRear`
  are 1.0f from +0x2a and +0x2e. After that all three are on the stack. Android's `int32 wheelId = 0; float wheelScale
  = 1.0f, wheelScaleRear = 1.0f;` reproduces those entries under r15c. Their addresses go to `sscanf`, so cl 13 keeps
  the three stores and is 1064 bytes off from +0x15. PC has none of them. `CTimeCycle::Initialise`'s `fDirLightMult`
  (DIE 3614) is 1.28f from +0x1e. With the initialiser, cl 13 is 953 bytes off from +0xf and needs a 1.28f constant
  that PC's .rdata doesn't have. Both sites are RV notes (FileLoader_overlay.cpp:1795, Init_overlay.cpp:1562), because
  PC's own text has no initialiser there.
- **Equal offsets don't separate the forms.** When the constant's first use comes right after, clang starts the range
  at that use wherever the store is. `CCarCtrl::ChooseModel` (424ce0) has `Gang` constant 0 over [+0x1ce,+0x1ea). An
  initialiser, a later `Gang = 0;` and Android's form all give that list, so ours (`Int32 Gang = 0;`,
  carctrl.cpp:1658) is undetermined, not backed.

This extends [11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md): a range that
starts at the declaration comes only from the initialiser. It works the same way as
[11-21-1657](2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md),
which covers locals that nothing reads, but here the locals are live. A range that starts after a call or a statement
is an assignment there instead
([11-20-0306](2026-11-20-0306-a-constant-range-that-starts-after-the-declarations-with-a-line-0-row-is-a-statement-not-initialisers.md)).
cro's kit is in `~/.cache/gtasa-pc/fm/cro/kit/`. `scan1.py` lists libGTASA's constant locals, `acomp.py` and `acmp.py`
compile Android's units and compare the entries, and `vloc.py OBJ MANGLED [names]` prints one function's locals with
their ranges as offsets from its start. The leads are in `cro-result.txt` and `cand1.txt`. They include the 817 locals
whose entries Android's own text doesn't reproduce. For 285 of them, Android's compile has no constant entry at all,
for example `GetDefaultCopCarModel`'s `desiredCopCar`, 0x20b from +0x18. Each of those is a constant assignment that
both texts lack or place somewhere else.

**The second round (cro2, #3957).** cro2 sorted cro's 817 locals by where libGTASA's first constant range starts. It
starts at the declaration's own program point when the instruction before the range belongs to a line above `decl_line`
and the one at its start to a line at or after it. There were 66 such locals with no initialiser in ours and 173 that
ours already initialises. For the other 509 the range starts later (`~/.cache/gtasa-pc/fm/cro2/tri1.txt`). For the 66,
`kit/sp2.py` splices `= k` at Android's declaration, compiles it with r15c and compares the start offset. cro2 landed 29
locals in 22 functions that way, each with the same bytes. Fifteen are audio locals (`= 1.0f`, `= -1`, `= -100.0f`, `=
0`). One is `CRenderer::ScanSectorList`'s `i` (Renderer.cpp:1054), which is 5 over [+0x14,+0x172) and then 4. Ours set
`i = 5;` just before the loop, and a splice of that gives no such range, so it is now `int32 i = 5;`.

Two more locals are tagged #3818, because the backed form changes bytes that PC's bytes don't rule out:

- `CAEVehicleAudioEntity::ProcessPlayerTrainBrakes`' `fLinearSpeed` (DIE 9543) is 0 over [+0x20,+0x42). That is
  Android's `= 0.0f` with no else, and ours sets it in an if/else, which gives no such range. Android's form is 29 bytes
  off from +0xf (AEVehicleAudioEntity.cpp:6925-6929). aud36 (#3969) re-ran the trial and saw why: cl 13 loads the
  0.0 constant at the top, an `fld` of it after the GetPad call. That is scheduling, not a store PC's bytes leave out,
  so the tag is right and an RV note would not be
  ([11-22-1800](2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)).
- `COMMAND_GET_SEQUENCE_PROGRESS`' `iProgress` (1634) is -1 over [+0x16b6,+0x16d2). That is Android's `int iProgress =
  -1;` with a single `!=` test, and it is 4848 bytes off from +0x33 (script9.cpp:1116-1121).

One more escaping address got an RV note. `CFont::ProcessCurrentString`'s `PreviousColourTokenUsed` (1526) is 0 from
+0x3c, and its address goes to `ParseToken`. As an initialiser it is 716 bytes off from +0x11 (font.cpp:1204-1207).
aud36 (#3969) re-ran that trial: the initialiser's store joins the zero stores at the top, ahead of the colour copy.
PC stores `mov byte [esp+0xf], 0` at 71a24c, after the colour copy and FirstWord's `mov bl, 1`, beside
LastWordEndx's zero. The slot is the same, so what PC's bytes show is the store's place, and the RV note is right. The
range didn't pick a form there anyway. Under r15c, ours, an assignment after the colour copy, also starts it at
+0x3c, as with `Gang` above. The same holds for `CCarCtrl::PickNextNodeRandomly`'s `bComingOutOfOneWayStreet` (5037,
0 from +0x12 and then 1). Ours assigns `false` as the first statement after the declarations (carctrl.cpp:3806), which
is the same program point, and cro2 found the same for the streaming `radius` locals, `CText::Load` and
`CCoronas::Update`. Those stay undetermined. Where a splice of Android's initialiser doesn't give libGTASA's list
(`WeaponReload`'s `SoundID`, whose body in libGTASA is mobile's, `IsRespondingToEvent`'s `b` at +0xa against +0x14,
`PlayIdleAnimations`' `bFoundAnim`), nothing was changed.

**The third round (cro3, #3966): ranges that start later than the declaration.** cro3 took cro2's 509 locals whose
constant range starts after the declaration's own program point (416 outside Vehicles/, in about 311 functions). It
found first that the tool it began with moves the starts. `tools/line-diff.py --keep` compiles our body under `#line`
directives with joined statements, and its objects put constant range starts a few bytes away from a plain compile's.
`CTheScripts::AddToListOfConnectedLodObjects`' `free_index` (DIE 782) is -1 from +0x1c in libGTASA. line-diff's
object starts it at +0x8, but a word-for-word splice of our text into Android's file gives +0x1c, so ours was right
already (script11.cpp:548). Read range starts only from such a splice: the function's text in place of Android's
definition, compiled with r15c (`~/.cache/gtasa-pc/fm/cro3/kit/sx.py`). Of the 311 functions, 128 don't compile in
Android's file (PC-only names and signatures). In 127 locals ours already gives libGTASA's list. 61 differ where our
r15c code isn't libGTASA's, and 57 differ with identical code, which was the worklist.

Seventeen locals in eleven functions got libGTASA's initialiser, each with the same bytes. In each, the old text's
splice lacks libGTASA's range and the landed text's splice reproduces the whole list:

- `CRenderer::ScanSectorList_ListModels` (5535d0): `i` (DIE 2533) goes 5, 4, 3, 4, 3 from +0x12. Our `for` loop gave 0
  from +0x8c. It is now `int32 i = 5; ... while (i--)`, the form `ScanSectorList_ListModelsVisible` already had
  (Renderer.cpp:1333, 1340).
- `CPedType::LoadPedData` (608b30): `nHates`, `nDislikes`, `nLikes` and `nRespects` (DIEs 124-127) are all 0 from
  +0x16, so each got `= 0`, and the resets in the branches stay (PedType.cpp:44-47).
- `AnimatePedColModelSkinned` (4c6f70) and `AnimatePedColModelSkinnedWorld` (4c7170): `nBone` is -1 over
  [+0x2a,+0x126) and [+0x34,+0x94) (PedModelInfo.cpp:161, 211).
- `CAEVehicleAudioEntity::ProcessDummyStateTransition` (4fca10): `Volume` (-100.0f) and `Frequency` (1.0f) are both
  constant from +0xe (AEVehicleAudioEntity.cpp:2897-2898).
- `CWeapon::FireM16_1stPerson` (741c00): `fCameraShakeMult` (DIE 2682) is 0 over [+0x2a4,+0x2ba), the switch's
  fall-through value (Weapon.cpp:2836).
- `CStreaming::StreamZoneModels_Gangs` (40aa10): `requiredGangCars` (DIE 5649) is 0 over [+0x22,+0xbe)
  (streaming.cpp:3100).

The others are `DrawTriPlants`' `farDist`, `FindTargetOnGround`'s `fHeading`/`fHeadingDiff`,
`LoadPlatecharsetDat`'s `tokenCount`, whose loop reset stays, and `FxManager_c::Render`'s `brightness`. So a
constant range that libGTASA starts before any assignment our text has, and that a word-for-word splice of `T x = k;`
reproduces exactly, is an initialiser, and cl 13 drops the dead store. One site stays a lead.
`CCarEnterExit::GetPositionToOpenCarDoor`'s `fWideVehicleXBlendOffset` (DIE 782) is 0 only from +0xf2, in the
bike/tandem branch, where ours starts it at +0x18 (TaskCarUtils.cpp:192). Dropping our initialiser loses the range
altogether, so which form the original had is unknown. The other leads are in `~/.cache/gtasa-pc/fm/cro3-result.txt`:
loops where ours folds the local to a `const_value`, starts a statement apart, extra later constants, and
`PreprocessClothesDesc`'s `j` and `k`, whose lists are each other's.

**The fourth round (cro4, #3973): the functions that didn't compile, and the statement shapes the ranges show.**
cro4 brought in brc's prelude and shim kit (the PC-only names and mobile signatures a function needs in Android's file)
without moving a line of the function. Its `kit/sx4.py` replaces the nearest blank line above Android's definition
with an `#include` of the prelude, and puts an `#include` of the postlude on a new line after our body. There are no
`#line` directives, so range starts come out as a bare word-for-word splice gives them. On a function that compiled
bare (40a560), the kit gives the same bytes and lists. 108 of cro3's 128 functions then compiled, and 11 lists in 9
of them differed with byte-identical r15c code. Those and cro3's leads were the worklist. Seventeen locals in sixteen
functions changed, all with the same cl 13 bytes, and in each the landed text's splice reproduces libGTASA's whole
list for the local. Four shapes came out of the ranges:

- **A constant range that ends at a `vadd` on the compound operator's column is `x = k; x += expr;`.** In
  `CCarCtrl::WeaveForObject` (426bc0), `ProjectedSize` (DIE 4743) is 0.3f over [+0x158,+0x17a), and the `vadd` that
  ends it is on 4807:16, the `+=` one tab in. In `WeaveForPed` (426970) it is 0.8f over [+0x9c,+0xc0), with the
  `vadd` on 4656:16. A one-statement `ProjectedSize = 0.3f + ...` puts the `vadd` at the `+`, far to the right. clang
  puts the constant on the right either way, and cl 13 gives the same bytes (carctrl.cpp:3464-3465, 3581-3582).
- **A bare top-level DIE whose constant range starts at an inner block's first instruction is an assignment at the
  top of that block.** `CCarCtrl::GenerateEmergencyServicesCar` (42f9c0) has `SearchDist` (DIE 12142, nothing reads it)
  constant 30.0f over [+0xa4,+0x208). +0xa4 is the accident block's first instruction, the `GetAccidentManager` call on
  12174:16, after the test on 12169. LLVM 5 then keeps the constant to the function's end. Ours had an initialiser,
  which gave a `DW_AT_const_value`. It is now `float SearchDist;` and `SearchDist = 30.0f;` first in the block
  (carctrl.cpp:9009, 9036). The other way round, `CWorld::CallOffChaseForAreaSectorListVehicles` (563a80) has
  `bTouching` (5268) at 0 from +0xf6, the inner `bTouching = false;`, and 1 from +0x15c. Our top-level `= false`
  started the 0 at +0x12, so the initialiser was dropped (World.cpp:588, 621).
- **`if (x < k) x = k; return x;` leaves a constant k range from the select to the end, and `return x < k ? k : x;`
  none.** `CPlayerPed::GetWeaponRadiusOnScreen` (609cd0) has `fScopeSizeMult` (2352) at 0.2f over [+0x78,+0x98), from
  the 0.2f load on 2374:20 (the `<`), just before the `vmax.f32` on 2374:5, to the end. The ternary gave no constant
  range, and the if-clamp gives it exactly (PlayerPed.cpp:490-493).
- **A range that starts a statement apart from ours places the statement.** cro4 moved each assignment or declaration
  to where libGTASA's rows leave room and the splice's start equals libGTASA's.
  - `CTheZones::Init` (572670): `MaxZCoord` (94) is 2000.0f from +0x74. Only `MaxZCoord = 2000.0f;` right after
    `TotalNumberOfZoneInfos = 1;` gives +0x74; after `ZonesRevealed` it gives +0x62, and our old place after the
    loops +0x56 (zones.cpp:271-273).
  - `CEntryExit::WarpGangWithPlayer` (43f1f0): `bCanWarp`'s DIE is on 1681, between the 1679 and 1684 rows, and its
    range starts at +0xd0. Ours declared it before `iOffset++;` and started it at +0x90 (entryexits.cpp:1151-1153).
  - `CCollision::SphereCastVsEntity` (419f00): the DIEs are `bTryDoubleSided` 7891, `zTolDoubleSided` 7892 and
    `pVertices` 7894, with the inlined `CalculateTrianglePlanes` called on 7893. `zTolDoubleSided`'s range starts at
    +0x21e, just before that call, so the declaration went ahead of it (Collision.cpp:3251-3253).
  - `CTaskSimpleSitIdle::ProcessPed` (637a60): `triggeredLookAt` (1495) is 1 from +0x1be, and the rows go from the test
    (1502) to the LookAt call (1506). `= true` went before the call (TaskBasic.cpp:3414).
  - `CTaskSimpleKillPedWithCar::ProcessPed` (6564a0): `eHitType` (811) is 0x32 from +0x156, after row 839's store, so
    the RUNOVERBYCAR store went after the two `m_vecMoveSpeed` stores (TaskCollisionResponse.cpp:1300-1302).
  - `CWaterCannon::Render` (728da0): `bOffsetCalculated` (169) is 1 from +0x22c, after row 223:25. It went after
    `Offset[0] *= 0.05f / Length;` (watercannon.cpp:151-152).

The plain initialisers were `FlyAIPlaneInCertainDirection`'s `HeightDiff = 50.0f` (10579, [+0x300,+0x33e)),
`GenerateRoadBlockPedsForCar`'s `weaponType = WEAPONTYPE_UNARMED` (502, 0 over [+0x56c,+0x5a0)),
`ProcessVehicleRoadNoise`'s `fLinearVolume = 0.0f` and `fMaxVolume = -100.0f` (5200 and 5201, both from +0xe),
`C3dMarkers::PlaceMarker`'s `bFoundWaterHeight = false` (3237, 0 from +0x20) and `CWeapon::FireAreaEffect`'s
`fShotHeading = 0.0f` (2198, 0 over [+0x26,+0x2b4)) (carctrl.cpp:1021, roadblocks.cpp:332,
AEVehicleAudioEntity.cpp:4102-4103, specialfx.cpp:1820, Weapon.cpp:1752). `fMaxVolume`'s last range (-12.0f) starts
at +0x1ce in libGTASA and 12 bytes later in the splice with or without the change, so that entry stays apart. The
leads are in `~/.cache/gtasa-pc/fm/cro4-result.txt`. `ReportCollision` (4dba10) is tagged #3547, and there
libGTASA's `bBottomedOut` = 1 and `SurfaceB` = 0x43 both start at +0x22c, so a placement that gives both might pay that
tag. `StreamZoneModels`' `i`, garages' `C` and `NumCarsInGarage`, `DrawFadeState`'s `state` and `timer`,
`CalculateNewVelocity`'s `fRate` and the CustomBuilding pipelines' `passMask` stay undetermined.

**The fifth round (flt, #3982, and lds20, #3976): mobile bodies matched by instruction.** flt took the constant
initialisers the earlier rounds skipped in the fleet's folders (Vehicles, Task, Peds). In a function whose r15c code
isn't libGTASA's, because mobile edited the body, the range's start offset can't be compared directly. Map it by
instruction instead. flt's `ctx.py` (`~/.cache/gtasa-pc/fm/flt/kit/`) prints the instructions round a range's start in
the exact landed-text splice and in libGTASA. If the range starts at the same instruction in both, and the old text
gives no range, the initialiser is backed. Each list and start instruction below was re-read:

- `CAutomobile::VehicleDamage` (6a7650): `fSideForce` (2917) and `fSideOffset` (2918) are const 0 from +0x59a, the
  `sub.w r0, r8, #0x1` that starts the switch on 2921:4. The splice of `= 0.0f` on both starts them at the same
  instruction (+0x592 there), and the old text gave no constant range (Automobile.cpp:2942-2943). libGTASA's body is
  3,860 bytes and the splice's 3,764.
- `CBike::ProcessAI` (6bc930): `fLeanForce` (3409) is const 0 from +0x2d8, the `addw r2, r4, #0x664` on 3410:21 right
  after the `ProcessControlInputs` call. The splice of `= 0.0f` starts it at the same instruction (+0x3d2 there),
  though the bodies are 1,504 and 1,512 bytes (Bike.cpp:2000).
- Where the body compiles the same, the offsets match outright: `CHeli::ProcessFlyingCarStuff` (6c4e60) has
  `fRotorRadius` (723) const 0 over [+0x1b6,+0x1f6) and then D0, and the splice of `= 0.0f` gives that list and
  1248/1248 bytes (Heli.cpp:543). `CTaskSimpleCarGetIn::ProcessPed` (64db30) has `fPushForce` (1984) const 1.0f over
  [+0xac,+0xd2) and then D0, and `= 1.0f` gives it with 268/268 bytes. The assignment after it stays
  (TaskCarAccessories.cpp:1184-1185). Its columns (libGTASA 1985:20, :42, :61 and :68 against the splice's :16, :39, :59
  and :67) say mobile spells that assignment another way, so it wasn't touched.
- lds20 settled spl's lead in `CAudioEngine::Initialise` (5b9c60): `BytesRead` (68) is const 0 over [+0xe,+0x108), from
  the first call after the prologue (71:2), and then R6. The splice of `int BytesRead = 0;` gives that list and the
  parent's text doesn't (AudioEngineInit_overlay.cpp:442).

**The sixth round (cro5, #3996): range starts mapped by instruction diff.** cro5 took the 147 locals cro3 and cro4
had set aside because the r15c code isn't libGTASA's, and made flt's method automatic. `al.py` and `al2.py`
(`~/.cache/gtasa-pc/fm/cro5/kit/`) align our splice object with libGTASA by a difflib over funcdiff's two instruction
listings, with branch targets and pc-relative offsets masked, and map each libGTASA range start to ours. A start that
maps to an instruction with a few identical instructions on each side, where ours has no such range (MISS), is a
candidate; a start inside a differing region (UNMAPPED) is mobile-edited code and is skipped. Nine functions landed
with the same bytes, each re-spliced with the exact landed text. Each list below was re-read:

- **A range that starts at the same instruction as a sibling's is an assignment next to it.**
  `CAEVehicleAudioEntity::ProcessPlayerProp` (4fd290) has `fStalledVolume` (6288) const 0 from +0x3a0, the same
  instruction where `fStalledFreqFactor` (6287) becomes const 1.0f. So `fStalledVolume = 0.0f;` goes right after
  `fStalledFreqFactor = 1.0f;` (AEVehicleAudioEntity.cpp:4781-4782, and 5640-5641 and 7289-7290 for
  `ProcessDummyProp` and `ProcessPlayerJet`). Android's initialiser starts it at +0x12, the function's top, so it's
  ruled out.
- **A declaration after the stores it follows.** `CEventDamage::ComputeDeathAnim` (4b3a60) has `fKnockDownForce`
  (2814) const 0 from +0x2a, after the four member stores. It's now declared after them (Events.cpp:1722); before, its
  range started at +0x16.
- The others: `PlayLoopingCollisionSound`'s `fRelativeFrequency = 0.0f`, the CRAWLOUT arm's `fZBlend = 0.0f;` before
  the fXBlend division in `CTaskUtilityLineUpPedWithCar::ProcessPed`, `RandomPedIndex = -1;` after `PedPoolIndex = ...
  GetSize();` in `ProcessCommands700To799`, `ProcessBuoyancy`'s `float fPow = 0.0f;` and `PitchForSlope`'s `fHipAngle`
  and `fApplyAngle`.
- **In a count-fragile function an initialiser isn't free.** `CCarCtrl::GenerateOneRandomCar` (430050) has `DirX`
  (761) const 1.0f and `DirY` (762) const 0 from +0x10. `float DirX = 1.0f; float DirY = 0.0f;` reproduces both, but the
  float literals move the unit's count keys, and cl 13 then differs in 430050, 4341c0 and 435830. They stay bare
  (carctrl.cpp:583-584), a lead for a paid change.

cro5's leads are `AddAudioEvent`'s `fFrequency = 1.0f` at the PED_DRIVE_OVER block's top, script8's a/b/c/d line form
(libGTASA's b and d are 1.0f) and `LoadMissionText`'s `bRead*` stores (`~/.cache/gtasa-pc/fm/cro5-result.txt`).

flt also left a lead on cro4's `FlyAIPlaneInCertainDirection` (423000), and aud38 (#3993) has since landed it.
`HeightDiff` (10579) is 50.0f over [+0x300,+0x33e), and the first row after the DIE is the `vcmpe` of `Speed <
TakeOffSpeed` at 10583:7, four lines down. Ours had that test five lines after the declaration, with `HeightDiff =
50.0f;` again at the top of the take-off arm. A splice with the arm's assignment dropped gives the same list, so the
list never backed that second store
([11-19-2311](2026-11-19-2311-the-splice-test-compiles-one-candidate-at-a-time-in-androids-file-and-reads-code-rows-and-dwarf.md)).
It has no row either, and only the layout without it puts the test four lines down, so aud38 dropped it with the same
bytes (carctrl.cpp:1021-1025). A store of the value the local already holds on that path leaves no trace in the list or
the rows, so Android's text for one backs nothing unless nothing else explains the range it was read from. The
bare-declaration locals flt landed are in
[11-23-1817](2026-11-23-1817-a-row-on-a-locals-dwarf-line-with-its-value-set-there-is-an-initialiser-at-the-use-no-row-there-is-a-bare-declaration-and-the-columns-decide.md).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
