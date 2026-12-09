# 2026-11-27: #3750/#3751 (tpl) cl 13's rounds for class-template copies, and CPool's Flush after the class

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone, so every
inline copy has to come out in the original's order. Take the template causes in cpo's census (#4249, #3750
7216644711): CPool<T>'s copies inside the class (28 after #4249), Store.h's 9, `<std>`'s 12, Pools.obj's 17 Flushes,
GetSlot's 9. Work out cl 13's exact instantiation order, compare it with the original's per object, and land what
backed text gives it without new symbols or with a backed payment.

**Answer:**
- **cl 13's rule** (docs/symptoms/2026-11-27-1530-*): a unit's class-template copies come in rounds, each with an
  in-class phase (members whose bodies are in the class) and then an after-class phase (members defined after it).
  Inside a phase it's class by class, in the order the specialisations were instantiated, and members in declaration
  order. What an in-class body names joins its own round (in-class members its phase, after-class ones the round's
  after-class phase); what an after-class body names goes to the next round. Round 1 is what the unit's own code names.
  So the side of the brace a body is on decides its phase, and the declaration only its place in the phase. That's
  why cpo's trial E (GetSlot's declaration moved) changed nothing.
- libGTASA's DWARF layout of Pool.h (in the class GetStorageSize, GetSize, GetIsFree, GetReference,
  SetCanDealWithNoMemory, SetIsFree and SetReference; the rest after it at Pool.h:107-424) gives the original's runs
  under that rule: Pools.obj, OctTree.obj, entryexits.obj, ColStore.obj, stuntjump.obj and most of IplStore.obj.
- **Landed: Flush after the class** (Pool.h:249 in the DWARF). ~CPool's in-class body names it, so it comes in the
  round's after-class phase, after every pool's accessors, as the original's 17 Flushes at 54fa10-54ff10 do.
  - Copies out of order (seq2): 1,126 → **1,109** (Pools 17 → 1). Own functions stay at 18.
  - +1 symbol in every unit (Pool.h is in the precompiled header). count-windows.py on the tree: every fragile
    function matches at 0, and the joint room is -2..+1.
  - Same bytes.
- **Not landed: the whole DWARF layout.** It takes the copies to 1,089 but costs 30 symbols: each body moved out of
  the class costs 1 and 1 per parameter (il-dump's numbers add up exactly). That flips 51a740, 51b850, 55d0e0 and
  5f8180, as cpo's trial B did. header-pool.py's backed `add` rows for the precompiled header that PC has with the same
  signature are only a few symbols, nowhere near the +34 needed (or -30). A part of the layout doesn't help: with Flush
  out, moving one more cost-1 body out as well (`~CPool`, GetNoOfUsedSpaces, Empty, `New()`) puts more copies out of
  order, not fewer (2,082, 2,077, 2,057 and 2,106 in the 38 CPool units, against 2,056 with Flush alone). A member's
  phase follows its callers' side as well as its own, so the layout pays off only whole.

## Method (scratch `tpl/`, backed up in `~/.cache/gtasa-maintainer/tpl/`)

- `cc.py`: compiles a scratch unit with cl 13 and the game's flags (no precompiled header) and prints its `.text`
  sections in order. The units `t/a.cpp` to `t/j.cpp` are the symptom file's table.
- `spec-pool.txt`: ord9's `spec.py` on libGTASA's DWARF for Pool.h and Store.h. A specification DIE with a
  `DW_AT_decl_line` and no `DW_AT_decl_file` is a body after the class. Android's `tools/defsites.py` counts both kinds
  as in the class, as it only looks for a `DW_AT_decl_file`.
- `unit.py`: compiles one unit of src/ with the build's flags and precompiled header, and lists its copies against
  the original's addresses. `tsum.py` does that for the 38 units that have CPool copies and adds up what a longest
  increasing run leaves out.
- `measure.sh` and `gates.sh` are cpo's, with `bssdump.py` added: each object's `.bss` symbols, compared with main's.

## Leads

- **The whole Pool.h layout** needs a +34 (or -30) backed payment in the precompiled header's closure, or other
  DWARF after-class moves there that fix copies too and add up to it. Each body out costs 1 + its parameters.
- **Store.h** is pgp's (#3750 7216663478). By this rule, ForAllItemsUsed after the class (libGTASA's Store.h:68) puts
  ModelInfo.obj's ten after every store's in-class members, as the original's 4c6020-4c61d0 are. It costs
  1 + 1 parameter in every unit that reads Store.h.
- **`<std>`** (AEUserRadioTrackManager.obj 33, Game 4, PedAttractor 1): the VC7 headers can't change, so only the
  units' use order can. The original has `allocator<tUserTrackInfo *>` ahead of `allocator<char>` in a round where
  ours has them the other way, so the specialisations were first instantiated in another order. Not worked out.
- **MemoryMgr.obj's CMemoryHeap::GetMemorySize, GetBlockSize and GetBlockId** (72f610-72f630) come after CStack's
  copies in the original, and InternalRealloc, RegisterMalloc and RegisterFree wait for them. That's a hold in
  MemoryHeap.h, not a template: the DWARF has those bodies in the class (MemoryHeap.h:126-129).

Gates: see the pull request.
