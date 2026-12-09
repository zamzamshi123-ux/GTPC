# 2026-11-12: Untried copies, round 10 (nunt11)

**Done:** diffed round 9's PR-flagged slots against a fresh sweep (no slot became free: the units #1990, #1991, #1994 and
#1996 freed had no copies left), then ran the full fixed sweep (`sweep7all.py`, `ulistall.py`, `owner.py`) and the
object-order method over free units. 63 functions match:

- Pools.cpp (59 new, 17 renamed). The run filed under Placeable.cpp, `54f690`-`54ff10`, and the GetNoOfUsedSpaces copies
  `550300`-`550ef0` are the CPool copies Pools.cpp writes. Written in Android's function order (Initialise first), the
  object puts the classes in Initialise's order; `CObjectPool::GetStorageSize()` (a body for Android's declared
  `return sizeof(S)`) as the size of MakeSureSlotInObjectPoolIsEmpty's memcpy gives `54f690` (`mov eax, 19Ch`); the
  pools' GetNoOfUsedSpaces come out with a bare call per pool in CheckPoolsEmpty (FAKEMATCH #2018), which also moves
  CheckPoolsEmpty to the original's place after the deleting destructors. The slots: `54f6a0`/`54f6b0` the object pool's
  GetIsFree and GetNoOfUsedSpaces; `54f6d0`-`54f9f0` GetIsFree/SetIsFree/SetReference for PtrNodeSingleLink,
  PtrNodeDoubleLink, Ped, Vehicle, Object, Task, TaskAllocator, PedIntelligence, PedAttractor (no GetIsFree for Vehicle,
  whose copy carctrl.cpp has, or Object, whose copy is `54f6a0`); `54fa10`-`54ff10` the 17 Flush copies in Initialise's
  order; `550300`-`550ef0` GetNoOfUsedSpaces after each constructor and destructor. The rows at `5501e0`...`550ea0` were
  accepted as Flush, but the object writes each pool's destructor right after its constructor: they are now the
  destructors, and Flush has the 17-copy block (an experiment with Flush defined outside the class reproduces that block;
  not committed, the header keeps it in the class).
- ModelInfo.cpp (3): `CStore<CPedModelInfo, 278>::SetItemsUsed` (`4c5fe0`), `CStore<C2dEffect, 100>::SetItemsUsed`
  (`4c6000`) and `C2dEffect`'s constructor (`4c6010`), each where the object writes it after its class's Init.
- AEDataStream.cpp (1): guiddef.h's `operator==(REFGUID, REFGUID)` (`4dc170`), with QueryInterface comparing
  `IID_IUnknown == riid` (round 7's lead); `riid == IID_IUnknown` changes QueryInterface by 5 bytes.

**Decided:** left:
- `59f020`: Object.cpp's copy of `CEntity::SetTypeObject` (`and al, 0FCh; or al, 4` sets the type to 4). Android's
  `SetTypeObject()` in `CObject::Init` emits it, but the new Entity.h inline moves ConstructStatLine (55a780) and
  AllocateDefaultTasks (5f8180) after #2009; Stats.cpp and PedGroup.cpp are busy, so their pads weren't re-tuned.
- `53c4e0`: Game.cpp's `std::_Ptr_cat<const CTask *>` copy, but PedAttractor.cpp has that name accepted at `5e9f10`
  (Game.cpp, earlier in the exe, is its first definer); PedAttractor is another agent's.
- `4102f0`/`410300`/`410320`/`410330` (ColStore.cpp's run; claimed in the last 6 hours), `5b32e0` (FileLoader_overlay.cpp
  busy), `53c4f0`/`53c530` (two `ret` slots for one `_Destroy`), and round 9's other leftovers.

**Next:** `59f020` once the fragile functions have headroom; `53c4e0` with PedAttractor's `5e9f10` renamed; ColStore's
getters. Helpers: `/home/owner/.cache/gtasa-pc/helpers/nunt11/`.
