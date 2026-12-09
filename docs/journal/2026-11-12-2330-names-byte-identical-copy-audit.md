# 2026-11-12: names, an audit of names accepted on byte-identical copies

**Done:** checked every accepted copy whose bytes another slot shares, for a name on the wrong one of the two. Three
signals: which objects emit the symbol (`SELECT_ANY` COMDATs in `build/src/*.obj`) and whether one earlier in link order
has a free slot with the same bytes (first definer, #1943); the order each object emits its functions in, against the
order of its slots (#2020); and callers, as a reference from compiled code would already have made `build.py` fail on a
wrong name. Seven rows change; the build matches with all of them.

| Address | Was | Now | Evidence |
|---|---|---|---|
| 572eb0 | asm (`sub_572EB0`) | `CGenericGameStorage::GetSlot`, Frontend.cpp | Android's `GetSlot` returns the value (`mov`), as this copy does; it's Frontend.cpp's copy, right after `CRenderer::SetLodDistanceScale` in its object and in the original's slots. functions.csv files it under Pad.cpp |
| 619020 | `int32 &GetSlot(int32)`, PCSave.cpp | asm (`sub_619020`) | `lea`: an accessor returning `&ms_Slots[i]`, which can't also be called `GetSlot(int32)`; Android has no such accessor, so it keeps its placeholder. PCSave.cpp writes `ms_Slots` directly (it's a friend), and GenericGameStorage.h's `GetSlot` returns `int` as Android's does |
| 4abcd0 | asm (`sub_4ABCD0`) | `CEventDamage::GetWeaponUsed`, Events.cpp | Events.cpp's object emits `GetInflictor`, `GetWeaponUsed`, `GetDamageApplied` in a row, and 4abcc0/4abce0 are the other two; Events.cpp is the first of the five objects that emit it |
| 685720 | `CEventDamage::GetWeaponUsed`, TaskPlayer.cpp | asm (`sub_685720`) | a later object's copy of a COMDAT Events.cpp already defines is dropped by the linker, so this is another `mov eax, [ecx+1Ch]` getter TaskPlayer.cpp uses first; nothing names it |
| 53c4e0 | asm (`sub_53C4E0`) | `std::_Ptr_cat<const CTask *const, const CTask *>`, Game.cpp | Game.cpp's `CPedAttractor::Shutdown` (`ms_tasks.clear()`, 53c8c0) instantiates it, and its object emits `deallocate` (53c4d0), `_Ptr_cat`, `_Destroy` in a row; Game.cpp links before PedAttractor.cpp |
| 5e9f10 | the same `_Ptr_cat`, PedAttractor.cpp | asm (`sub_5E9F10`) | dropped for the same reason; see below for what it may be |
| 61a130 / 61a2c0 | `~CPlayerRelationshipRecorder` / `Flush` | `Flush` / `~CPlayerRelationshipRecorder` | byte-identical (the destructor inlines `Flush`). cl writes a function after any callee defined below it, so `Flush` (Android defines it after the constructor and destructor, which call it) comes first, before `ClearRelationshipWithPlayer` at 61a150, and the destructor after the constructor (61a2a0), as our object has them |
| 404820 / 404890 | `CPool<CDummy>` / `CPool<CBuilding>::GetJustIndex` | swapped | byte-identical (both classes are 0x38 bytes). IplStore.cpp's copies come class by class (#2020): `CBuilding`'s `GetJustIndex` then `GetSlot` (404850), `CObject`'s `GetSlot` (404870), `CDummy`'s `GetJustIndex` then `GetSlot` (4048c0) |

**Scan results** (scripts below):
- No decorated symbol is accepted at two addresses. The only repeated names are file-local statics
  (`GetFXMatEnvTexture` in the three MBR pipelines, `getCharPXPY` in the two plate/roadsign managers) and
  `SetCompAlphaCB`, static in Entity.cpp and external in Vehicle.cpp: two functions either way.
- Every accepted row's unit object emits its symbol (the build needs it), so no copy was accepted by bytes alone from a
  unit that doesn't compile it.
- 234 accepted copies have an earlier object that also emits the symbol; in all but the cases above, no free slot with
  the same bytes sits in that earlier object's run, so our earlier object emits a copy the original's didn't.
- 63 rows are compiled by one unit but sit inside another unit's run that also emits them (e.g. 403da0
  `CModelInfo::GetModelInfo` in AnimManager.cpp, inside Building.cpp's copies; 4abca0 `CEventDamage::HasKilledPed` in
  EventHandler.cpp, inside Events.cpp's; 685700 `CWeaponInfo::GetCrouchReloadAnim` in Weapon.cpp, inside TaskPlayer.cpp's).
  Same bytes and name, only the unit differs, so they're left for the maintainer: the list is
  `/home/owner/.cache/gtasa-pc/helpers/names/unitmoves.txt`.

**Not certain, left as they are:**
- 5e9f10: PedAttractor.cpp's raw-pointer `_Ptr_cat` run has five slots (5e9ef0-5e9f30) where its object emits five
  (`CPed*`, `CPedTaskPair`, `const CTask*`, `CVector`, `CPedAttractor*`), and the `const CTask*` one is Game.cpp's. So
  the fifth slot is another function returning an empty tag (`_Iter_cat` of some iterator is one candidate), not
  something Android names.
- 53c4f0 / 53c530 (Game.cpp, bare `ret`): one is likely `std::_Destroy<const CTask*>` (our object emits it right after
  `_Ptr_cat`), but `TidyUpMemory` sits between them in the original and not in ours, so which one isn't settled.
- 404a10 (IplStore.cpp) vs 5b3160 / 5b3180 (ColAccel.cpp's `CRect()` and `IplDef()`): three names, two slots in
  ColAccel.cpp and one free slot in IplStore.cpp with the same bytes. If IplStore.cpp's original emitted either
  constructor, ColAccel.cpp's copy of it was dropped. As nn1 found, nothing IplStore.cpp compiles emits either now.
- 4047c0 / 4047d0 (IplStore.cpp, `CPool<IplDef>` / `CPool<CObject>::GetSize`, byte-identical): our object has
  `CObject`'s `GetSize` after `IplDef`'s `GetJustIndex` and `GetSlot`, the original has two `GetSize`s together; neither
  order fits both.
- 4abc90 (Events.cpp, bare `ret`, free) between `CPedDamageResponse()` and `HasKilledPed`: an empty inline Events.cpp
  uses that our object doesn't emit (`~CPointRoute`, accepted in EventHandler.cpp at 4b8af0, is one candidate).
- 4119c0 `CColBox()` vs 411b70 `CColPoint::GetPosition` (Collision.cpp, byte-identical, object order inverted): Collision.cpp
  is held by an open pull request (#2019), so not looked at.
- Virtual functions referenced only from asm vtables (e.g. 43e2c0 `CEventAreaCodes::GetEventPriority` and 4b8320
  `CEventLeaderExitedCarAsDriver::GetEventType`) aren't checked by the build either, as the vtables are asm. Their names
  came from vtable slots when they were accepted, so they're left.

**Learned:** a wrong name on a byte-identical copy survives only where nothing compiled refers to it: a call or a data
reference from src/ would have made the link put the call on the wrong copy. So the audit only needs the unreferenced
copies. Object order alone flags many inversions that aren't misnames (our objects emit some copies elsewhere, #1943):
a swap is only worth making where it makes both slots fit their neighbours, as at 61a130 and 404820.

**Next:** 572eb0 confirms Android's by-value `GetSlot`. The maintainer may want functions.csv to move 572eb0 to Frontend.cpp and
the 63 rows in unitmoves.txt to the units whose runs they sit in. Scripts: `/home/owner/.cache/gtasa-pc/helpers/names/`
(`scan.py` earlier emitters, `twins.py`/`an.py` byte-identical slots with references, `inv.py` order inversions inside a
unit, `run.py` one unit's slots against its object order, `refs.py` references in the original exe).
