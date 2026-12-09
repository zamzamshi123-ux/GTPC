# `const` on a local or a by-value parameter is byte-neutral under cl 13, and doesn't change the decorated name

Family: locals

**Symptom:** libGTASA's DWARF has `const` (or pointer-to-const, reference-to-const) on a local or a by-value parameter
where ours has none, or the other way round, and you can't tell from the bytes which one PC's source had.

**Try:** take the DWARF's qualifier. qul (#3674) did this for 60 of typ's 75 qualifier leads, adding `const` on 35 and
removing it on 25, and every one kept the same bytes (whole-file try-func, 0 failed). That included these cases:

- initialised local aggregate arrays, which cl 13 still builds on the stack with `const` (`whitespace[]` in
  LoadVehicleUpgrades and LoadClothesFile, `pUpgradePrefixes[14]`/`pReplacementPrefixes[9]` in
  `CAtomicModelInfo::SetupVehicleUpgradeFlags`, `aIdleAnims[4][2]` in `CTaskSimplePlayerOnFoot::PlayIdleAnimations`):

  ```cpp
  const UpgradePrefix pUpgradePrefixes[14] = {
  ```
- ints and floats with constant initialisers, which cl folds either way (CHeli::Render's `ROTOR_MOVING_MAX_ALPHA`
  lost its `const`, CTaskComplexBeInCouple::ControlSubTask's `fOffset` too);
- pointer-to-const locals that are then cast (ComputePedToFleeResponse's and ComputeVehicleToStealResponse's event
  pointers, with the casts as they were).

Top-level `const` on a by-value parameter isn't part of MSVC's decorated name, so it can be written in the definition
alone and the header's declaration left as it is. It links and matches:

```cpp
CTask *CPedIntelligence::FindTaskByType(const int iType) const    // PedIntelligence.h still has (Int32 Type)
CTaskSimpleHoldEntity *CPedIntelligence::GetTaskHold(const bool bOnlyReturnSecondaryTask) const    // and (bool ...)
```

The same went for removing it, in `CTaskSimpleAnim::CTaskSimpleAnim` and three `CreateSubTask(int iSubTaskType)`s.
Where `const` doesn't compile because the local is written again later, the DWARF's qualifier backs a single
initialiser. `CPedGeometryAnalyser::ComputeEntityHitSide` (5f1450) had `f0 += segmentplane_ds[i0];` after the
declaration. It took Android's one-statement form, which came out the same bytes:

```cpp
const float f0 = DotProduct(vPos, segmentplane_normals[i0]) + segmentplane_ds[i0];
const float f1 = DotProduct(vPos, segmentplane_normals[i1]) + segmentplane_ds[i1];
```

Leads to skip: a lead's local that's assigned after its declaration (a loop counter, a switch-assigned flag) or
written through a reference is a mispairing, not a qualifier. qul skipped five of these. The typedef spellings of the
same pairing are in
[11-21-0401](2026-11-21-0401-libgtasas-dwarf-keeps-typedef-names-so-a-plain-int-there-backs-int-over-int32.md).

**The parameter sweep (prm, #3758).** prm compared every mapped cl 13 function's parameter list with its libGTASA
formal-parameter DIEs directly, with no splice needed: 9,692 functions, including those whose splice never compiled.
The earlier passes had compared names only (rsw3), or reached only functions whose splice compiled (typ, qul). 15
functions in 8 files were left (16 signatures, with SetBassEQ's declaration), and all of them landed with the same
bytes:
- top-level `const` removed where the DWARF has none: six `CEvent*` constructors (CEventGunShot's `bSilent`,
  CEventKnockOffBike's four, ...; Events.cpp:602, 2970) and `CTaskComplexWalkRoundCar`'s `bGoingForDoor`
  (TaskCollisionResponse.cpp:521, where Android has `const` and the DWARF doesn't). The DWARF's `const` on the other
  parameters of those constructors stays;
- typedef respellings, which are free on parameters too, as they are on locals: `ClumpCollisionStreamRead`'s
  `RwInt32` (CollisionPlugin.cpp:56), `DisplayScriptStatUpdateMessage`'s `bool8` for `UInt8`, `FightHitCar`'s
  `UInt8`, the KillPedOnFoot constructors' `Int32`, and `SayJacked`/`SayJacking`'s `UInt32`;
- a header declaration's parameter renamed: `CAEStreamingChannel::SetBassEQ(Int8 mode, ...)` in the .h and the .cpp
  (AEStreamingChannel.h:68). cwprobe's rooms didn't move, as
  [11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md) predicts.

prm compared definitions, so two header declarations kept the old spelling: `DisplayScriptStatUpdateMessage(UInt8 type,
UInt32 index, float amount)` in Stats.h and `FightHitCar`'s `uint8 nColSurfaceType` in TaskAttack.h. libGTASA's
declaration DIEs (Stats.h:803, TaskAttack.h:250) have `bool8` and `UInt8`, and Android's headers (Stats.h:551,
TaskAttack.h:230) have `bool8 IncOrDec, UInt32 StatIndex, float fValue` and `UInt8`; aud20 gave the declarations
those. A declaration's typedef spelling isn't always its definition's, though: the DWARF declares the KillPedOnFoot
constructors with `int32 nCompetence` (TaskAttack.h:797, 986) and defines them with `Int32`, and
`CTaskComplexWalkRoundCar`'s declaration keeps `const bool` (TaskCollisionResponse.h:439), so check the declaration
DIE (the definition's DW_AT_specification) rather than copying the definition's spelling.

What's left differs by platform. 64 functions have another count (CPad's touch arguments, CMemoryMgr's extra one,
CAE*Channel's `pDirectSound`), and about 145 parameters have another underlying type (`u_native` for 75 file ids,
`GxtChar *` for `char *` 48 times, `SArray` for `std::vector`, `OALSource *`). Those change the decorated name, so
they stay as PC has them.

**The local sweep (loc, #3776).** loc did the same for locals. It paired every local of every mapped cl 13 function
with libGTASA's variable DIEs by name, then the leftovers in order where the type and depth agree and the DWARF's name
is unused in our function. That covered 9,641 functions, 86 of them through libGTASA's abstract (inline-only)
subprograms, which no earlier pass had compared, and 28,380 of our 29,400 locals were paired. 89 declarations in 44
functions were respelled and 11 locals in 8 functions renamed, all with the same bytes:

- 59 typedef respellings (`int`/`int32`/`Int32`, `UInt8`/`uint8`, `Char`, `Bool8`; `GetControllerSettingTextKeyBoard`'s
  `UInt8[5]` became `unsigned char[5]`);
- 27 top-level `const`, 24 added and 3 removed. That includes two initialised `RwV3d` aggregates
  (`CRealTimeShadow::SetLightProperties`' `Xaxis`/`Yaxis`), which cl builds the same way with `const`;
- 3 pointee `const`. `CPedGroups::IsInPlayersGroup`'s `pGroupMembership` became
  `const CPedGroupMembership *const`, and the two SetCarPlateMat callbacks' `pName` lost its `const`;
- renames such as `drawPlateTextEE`'s `Src`/`Dst`, which CustomRoadsignMgr.cpp's copy already had.

Where the DWARF has `const` and PC's code writes through the local or assigns it, the `const` doesn't compile, and
that is mobile's form, not a spelling. There were 2 such cases. `CAccidentManager::ReportAccident`'s
`const CAccident &accident` is written through on PC, and `CCarEnterExit::IsCarDoorInUse`'s `const int iDoorFlag1/2`
are assigned in a switch.

loc left two DWARF `const` locals that need the declaration merged with its value: GetGroup's `k` and InitSkinned's
`numBones`. lds11 (#3787) landed both with the same bytes, as `const int k(CMaths::Pow(2.0f, compressedIndex));`
(VehicleAnimGroupData.cpp:93) and `const int32 numBones = RpSkinGetNumBones(pSkin);` (RpAnimBlendClump.cpp:143).
The rows' columns pick the spelling
([11-22-0207](2026-11-22-0207-a-calls-row-column-is-the-callees-first-character-a-static-calls-class-qualifier-and-a-member-calls-member-name.md)).
Header declarations had no sweep of their own until hdd's below. prm compared definitions, and aud20 (#3780) fixed only the
two above. Their parameter respellings cost no count symbols (aud20's cwprobe `--full` maps were unchanged), so a
sweep of every header declaration against libGTASA's declaration DIEs was the lead left.

**The header declaration sweep (hdd, #3794).** hdd walked every function declaration in our headers with libclang and
paired 9,870 of them with libGTASA's declaration DIEs (the definitions' `DW_AT_specification`). It changed 143
parameters in 34 headers: 57 typedef or top-level `const` spellings (darkel.h's `Int32`/`UInt32`, World.h, Frontend.h's
`bool8`/`Int8`, hud.h's `RwBool`, `CMaths::Clamp`'s `const float` to `float`, Shadows.h, Ped.h, ...) and 86 names in 46
declarations. Bytes, the 470 objects' decorated names (llvm-nm) and every cwprobe map stayed the same. Two things the
DWARF doesn't give:

- **libGTASA's declaration DIEs have no parameter names** (none of the 674,320 `DW_TAG_formal_parameter`s under a
  declaration subprogram has a `DW_AT_name`, in nol5's dump). A
  declaration's names can only come from Android's header text. hdd changed a name only where Android's header and
  the DWARF definition agree, and every Android header name that differed from ours was the definition's.
- **clang emits no declaration DIE for a free function its own unit defines**, so a free function's header
  declaration can only be checked against its definition, as prm did.

Left as reported: 62 declarations with another parameter count on PC, and about 150 parameters of another underlying
type (`u_native`, `GxtChar`, `SArray`, `OALSource`), which would change the decorated name.
