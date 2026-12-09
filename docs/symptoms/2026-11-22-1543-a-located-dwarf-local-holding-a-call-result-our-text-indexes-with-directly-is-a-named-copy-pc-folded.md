# A located DWARF local holding a call result our text indexes with directly is a named copy PC folded

Family: locals

**Symptom:** ours writes a call's result straight into an expression, as `return
gMedicList[CTheZones::GetLevelPlayerIsIn()];`, and libGTASA's DWARF has a located local of a plain name on the line
before the one that uses it, and our text has no local of that name. Android's text names the result.

**Try:** name it as the DWARF does, on its own line, and use the name. nol6 (#3814) did that in streaming.cpp's five
`CStreaming::GetDefault*Model` functions (Cop, Medic, Ambulance, Fireman and FireEngine; streaming.cpp:2801, 2894,
2900, 2906 and 2927):

```cpp
    int32 level = CTheZones::GetLevelPlayerIsIn();
    return gMedicList[level];
```

libGTASA has `int32 level` located at 5201, 5340, 5349, 5358 and 5390, one line above each use. In GetDefaultCopModel
the inlined zones.h:169 load is interleaved with the 5202:21 rows, the array read in `\tint32 desiredCop =
gCopList[level];`, and 5201 has no row of its own, as the call is inlined. Android has the same copies
(its streaming.cpp:2689, 2776, 2782, 2788 and 2810). cl 13 gave the same bytes in all five, as a copy it folds
back. Look for these in
nol6's located missing items whose name Android declares and uses once
([11-22-1543](2026-11-22-1543-a-dwarf-local-with-a-constant-that-our-text-lacks-entirely-is-byte-neutral-almost-always-so-sort-a-scans-hits-by-androids-use-count.md)),
and check every one with its rows and try-func.

**What a named copy costs (nol7, #3823).** nol7 took nol6's located missing items whose name Android
declares and uses at most three times, outside the count-fragile units and mobile-only code (143 of 219), and kept a
local only when whole-file try-func was identical and libGTASA backed it: the located DIE at that line and scope, plus a
row at the declaration line or a use row whose columns fit the name. 20 landed in 17 functions, all the same bytes. A
named copy of a call's result or a load folds away under cl 13, in tiny functions (`void *mem =
CPools::GetEventPool().New(); return mem;`, Events.cpp:114-115, DWARF 73, `return mem;` on its own row 74:2;
HasRecordingFileBeenLoaded's `Index`, record.cpp:596-597, whose `!=` is at row 1298:47) and in a big one
(DoPathSearch's four, iRegionIndex, pNodeAddress, iNeighbourIndex and pLinkAddress, DWARF 1841-1861). Three kinds of
backed declaration changed the bytes, at every position the DWARF scope allows, and were tagged `FAKEMATCH (#3818)`:

- **a float copy takes a stack slot.** CEntity::SetupLighting's `float LightMult` (553dc0, DWARF 1028, rows 1028:24 and
  1029:3) is 56 bytes off from +0 with `push ecx` for the slot, also written as a declaration then an assignment
  (Renderer.cpp:660 (at 739c0a5c1), the tag; the declaration is at :680);
- **a ternary written as Android's `if` block** is other code: EnsureIplsAreInMemory's `pPlayer` (4053f0, DWARF 1026,
  rows 1026:21, 1027:5, 1028:14) with `if (pPlayer) { ... }` is 177 bytes off from +c (IplStore.cpp:753), and
  GetObjectsInFrustum's `pFrame` (554c60, DWARF 2621) with `if (pMatrix == NULL) { ... }` is 378 bytes off from +37
  (Renderer.cpp:1185). Our one-line ternaries stay;
- **two float operands of one compare as named copies:** CTaskComplexDiveFromAttachedEntityAndGetUp::
  CreateFirstSubTask's `const float fDistLeft = ABS(...)` and `fDistRight` (657820, DWARF 2686/2687, the if's row
  2688:11) are 151 bytes off from +1a, where ours compares the two `CMaths::Abs` calls directly
  (TaskCollisionResponse.cpp:1746).

The opposite case is a DWARF local with no location: DoPathSearch's `CandidateLink` (1714) has none. Android's form
without it is 522 bytes off from +1d8, so our copy stays, tagged (pathfind.cpp:2302). A missing location doesn't
mean the local was never set: `CandidateNode` (1713) has none either and is assigned on row 1850:19 (aud25, #3837). What
backs the tag is the rows. The index's load sits on the if's row 1863:11 (IsRegionLoaded inlined at 1863,
FindLinkPointer at 1865), and no row marks an assignment of `CandidateLink`.
Six unused CRGBA constants nol7 found aren't named copies. PC's bytes rule them out
([11-22-1800](2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)).
nol7's leads (PreRenderAfterTest's pTaskLeaveCar/pTaskDragPedFromCar, PlantsMgr's pAtomicModelInfo, TaskGoTo's two
`gtp`, the 110 no-location items) are in `~/.cache/gtasa-pc/fm/nol7-result.txt`.

**A fourth kind, and more of nol7's leads (nol9, #3830).** nol9 kept nol7's rule: a row at the declaration line, or an
inlined call whose call line is that line
([11-20-0710](2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md)),
and whole-file try-func identical. It added four, same bytes: `CVehicle::Render`'s `pModelInfo` (6d0e60, DWARF 880,
row 880:79; Android declares it ahead of mobile's FX-quality test, and PC's RemapDirt reads the same value),
FindUpgradeCB's `upgrade`, GetSpareHasslePosId's `testBits`/`res` (Vehicle.cpp:5271-5272, rows 8470:21; `res` has no
location, folded into `if (!res)`), and SetEnvMapCoeffCB's `(RwReal)coeff / 1000.0f` (VehicleModelInfo.cpp:1758, row
2697:58/64; without the cast `coeff` would be at 50, and aud25 notes `(float) coeff` fits as well). Three more changed
the bytes and were tagged `FAKEMATCH (#3818)`:

- **one named pointer copy changes an earlier x87 sequence's registers.** CPed::PreRenderAfterTest (5e65a0) with
  `pTaskLeaveCar` (7173) and `pTaskDragPedFromCar` (7180, in the else block, rows one tab deeper) is 2 bytes off at
  +233: eax and esi swap in an fsub pair ahead of the copies. `pTaskLeaveCar` alone does the same. In a big function
  one more local can renumber the register choice of code above it;
- **a ternary as Android's named local and `if`:** CPlantMgr::_ColEntityCache_Update's `pAtomicModelInfo` (5dc510,
  DWARF 783; the test row 792:11/28/31 fits `if (pAtomicModelInfo && pAtomicModelInfo->...)` exactly) is 143 bytes off
  at +25a;
- **a flag loop:** FxManager_c::FreeUpParticle's `bool8 done` (4a9400, DWARF 944, location list 0 then 1) as Android's
  `while (!done) { ...; if (!m_mustCreatePrts) done = ...; }` (rows 946:2, 953:7, 955:16) is 44 bytes off at +0, where
  `push ebx/esi` replaces `esi/edi`. rck (#3935) later landed the flag with `if (...FreePrtFromSystem(pFxSys)) done =
  true;`, which the location list backs and cl 13 gives PC's bytes for
  ([11-23-1432](2026-11-23-1432-a-const-value-0-on-a-flag-assigned-a-calls-result-is-clang-dropping-the-range-and-a-0-then-1-list-can-be-a-literal-true-store-or-b-equals-x-or-y-so-splice-before-converting.md)).

One was ruled out by PC's bytes, and got an RV note: CFileLoader::LoadCollisionFile's `uint16 index16` (538440, DWARF
680, FileLoader.cpp:373-376). PC loads it with `movzx` into an int and compares signed (`jge`, 0x4e20). The uint16
gives `mov ax`, `cmp ax`, `jae`, which aud25 measured as 326 bytes from +27.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
