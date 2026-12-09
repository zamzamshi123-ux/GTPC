# A DWARF local our text lacks goes at its DIE's scope, and Android's assigned form of it often gives a range libGTASA lacks where an unused declaration doesn't

Family: locals

**Symptom:** libGTASA's DWARF declares a local in a function and our text has nothing by that name. Android's text
has it, often assigned from a call (`CPed *medic = ...;`), and cl 13 gives the same bytes with or without it.

**Try:** write the local at its DIE's lexical depth and line, then splice the exact text into Android's file with
r15c and compare the local's location list, or its lack of one, and the DIE's depth and order. Don't take Android's
form on trust. lcl (#4008) wrote 44 locals in 41 functions from rsw12's list of 169, all with the same cl 13 bytes and
the fragile functions' rooms unchanged. Each list below was re-read:

- **Unused declarations, where Android's assignment adds a range.** `CStreaming::StreamAmbulanceAndMedic` (40a2a0) has
  `medic` (5400) and `ambulance` (5401) with no location, after `level` (5399). Android's assigned form gives them
  ranges, and plain `int32 medic; int32 ambulance;` gives none (streaming.cpp:2911-2912, and the same in
  `StreamFireEngineAndFireman`). lcl found the same for `GetPrice`'s `price` and `CreateAnimAssocGroups`' `pObj`, which
  stay leads. About 30 of the 44 are unused declarations like these: the DIE is all the evidence, and it backs only a
  declaration.
- **A value the DWARF names, in its own statement.** `CCollision::ProcessLineSphere` (412aa0) has `fDistance` (2142)
  in D2 over [+0x90,+0xbc) and `b` (2145) with no location. `float fDistance = DotProduct(vecDirection, vec);` and then
  `float b = -fDistance;` give both. Android's `b = fDistance` gives `b` a range libGTASA lacks (Collision.cpp:477-479).
- **A single-expression location.** `SetMaterialAlphaCB` (6fe220) has `matCol` (687) at `DW_OP_reg0 R0,
  DW_OP_plus_uconst 0x4` for the whole function, with no list. `RwRGBA *matCol = RpMaterialGetColor(pMaterial); RwRGBA
  color = *matCol;` gives it (CustomRoadsignMgr.cpp:98-99).
- **An invented local replaced.** `CTaskComplexWaitForBackup::CreateNextSubTask` had `const float f2 =
  m_fWaitDistance;`, which libGTASA lacks. Android's `DistSquaredToDisPed = vDiff.MagnitudeSqr();` gives libGTASA's list
  (TaskThreatResponse.cpp:348-353).

An unused scalar, or a local whose class has an inline constructor, changed no cl 13 byte in any of these functions,
PedGroup.cpp's and shopping.cpp's fragile ones included. Two kinds don't land. A no-location DIE that comes before the
formal parameters is a function-local static clang removed (#3549): `GetCdErrorString`'s `cdErrors` and
`SetEnvironmentMapCB`'s `coeff`. aud40 (#4025) has since found one of lcl's own, `LoadCutsceneData`'s `cutsceneImageId`,
to be such a static, and declared it `static`. And where Android's form reproduces libGTASA under r15c but changes cl
13's bytes, ours stays and is tagged: `LoadStreamedScript`'s `pScript` form, FAKEMATCH (#3818). Check first that the
local is the function's own and not an inlined callee's: lcl walked libGTASA's DIEs including the inlined_subroutine
scopes, and all 44 are in the function's own scope
([11-19-2311](2026-11-19-2311-the-splice-test-compiles-one-candidate-at-a-time-in-androids-file-and-reads-code-rows-and-dwarf.md)).
The kit is `~/.cache/gtasa-pc/fm/lcl/kit/` (`cand.py` splices one candidate, `inl.py` walks the scopes), and the leads
are in `~/.cache/gtasa-pc/fm/lcl-result.txt`.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA contradicts needs no FAKEMATCH tag, so a backed local that changes cl 13's bytes is now just left
out, untagged. `pScript`'s tag above is history.

**lcl's leads, landed (lds22, #4034), and a real name with the wrong value (lds23, #4048).** Each DIE and row below was
re-read:

- **A local that only holds a `new` result costs cl 13 nothing, and the `new` column gives its type's length.**
  `CTaskInteriorBeInHouse::Clone` has a `pTask` DIE on line 77, the line after the `{`, holding the new task from
  +0xc, and the `new` at 77:34. That's `\tCTaskInteriorBeInHouse *pTask = new`, so it's `CTaskInteriorBeInHouse *pTask
  = new CTaskInteriorBeInHouse(m_pInteriorGroup); return pTask;` (TaskInterior.cpp:74-75), and four more `Clone`s the
  same. `SitAtDesk`, `SitInChair` and `LieInBed::ProcessPed` got their `pAnim` the same way, as a depth-1 local tested
  right away.
- **A declaration with no location, then the value in the next statement.** `CShopping::GetPrice` (49ad50) has `price`
  with no location, the `.price` load at 642:32 and the return's `price`, `*` and `gPriceMultipliers` at 649:9, :15 and
  :17. `int32 price = ms_prices[item].price;` and `return price * gPriceMultipliers[level];` give every column, and
  dropped a cast in shopping.cpp, a fragile unit, at no cost (shopping.cpp:473-475). Android's `int32 price = ... *
  ...; return price;` gives `price` a range libGTASA lacks. `CAnimManager::CreateAnimAssocGroups` (4d3cc0) has `pObj`
  (780) with no location in the depth-3 block [+0xd8,+0xf0), after the formals, so it's not a static, and 784:35 fits
  `pClump = (RpClump*)pModelInfo->CreateInstance();`, not Android's `RwObject *pObj = ...` (:33). So it's an unused
  `RwObject *pObj;` at the start of that block (AnimManager.cpp:475).
- **A DWARF name doesn't make our statement right: read its list.** aud40 (#4025) guessed that
  TaskThreatResponse.cpp's two more `const float f2` locals were invented like WaitForBackup's. But `f2` is libGTASA's
  name in both functions. In `CTaskComplexInvestigateDeadPed::ControlSubTask` (697a00) its DIE is on 139, in a block,
  in D1 over [+0x118,+0x148), and `MagnitudeSqr` is inlined on 139 too. Ours and Android's `f2 = 1.0f; ...
  MagnitudeSqr() > f2 * f2` gave it a constant 1.0 range instead. lds23 wrote `const float f2 = vDiff.MagnitudeSqr();
  if (f2 > 1.0f)`, which gives libGTASA's range (TaskThreatResponse.cpp:112-113). Whether `1.0f` was `1.0f * 1.0f`
  can't be told from the rows. `CTaskComplexExtinguishFires::GetNearestFire`'s `f2` (D0 over [+0x6a,+0x78)) was
  already right (TaskThreatResponse.cpp:514).

**A class's `operator new` is called through the PLT, so read the `new` column from the row at that call (cln,
#4052).** clang 5's DWARF has no call column, and the pool `operator new` of `CTask`, `CEvent` and the rest is called
through the PLT like `::operator new`. The row at that `blx` gives the `new`'s column, and the constructor's call sits
4 columns right, at the class name. cln checked all 473 `return new X(...)` and `T *v = new X(...); return v;` endings
against libGTASA's local DIEs and these columns. `CTaskComplexWalkRoundFire::CreateFirstSubTask` (6584e0) has a
`CTask *p` DIE on line 2759, at depth 0, live from +0x60, with `blx CTask::operator new` at 2759:11 and the
constructor call at :15, which is no `return new` column. It's now `CTask *p = new CTaskSimpleGoToPoint(...); return
p;` (TaskCollisionResponse.cpp:2073-2074), and the splice gives p libGTASA's list. libGTASA's `new` sits 2 columns
left of ours (11 against 13), which is spacing. The 306 header `return new` inlines have no local DIE in any libGTASA
copy, and the 77 .cpp `return new` endings have none holding the result, with their `new` at depth+8. The 10 existing
`T *v` locals are all libGTASA's. Match the DIEs without filtering by line: this function's inlined same-file callee,
`ComputeDetourTarget`, has rows further down (2778, 2780), which hid it from cln's first pass.

**A constant local gives a constant range from where it's declared (lds24, #4051).** `CPostEffects::SpeedFX` (7030a0)
has `fShiftTweak` on line 6392, the line before `fShiftU`, as the constant 400.0f (`DW_OP_constu 0x43c80000`) over
[+0x15c,+0x400). Our `... / 400.0f` gave no such local, and Android's `fShiftTweak = shift` form gave a register range.
`float fShiftTweak = 400.0f;` with both divides through it gives libGTASA's list, with the same bytes
(PostEffects.cpp:1688-1690).
