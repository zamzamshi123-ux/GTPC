# 2026-11-30: #3751 (fpc) a ninth precompiled header for AnimManager

**Asked (maintainer, #3751):** package B's unattempted objects after #4431 (fpc's seventh and eighth headers, journal
2026-11-30-0119-fpc-*), backed forms first, else the smallest tagged one, for LINK 7 linking from sources alone (#4308).

**Done:** AnimManager's 5 copies in place, same bytes and `.bss`:

| object | form | copies out |
|-|-|-|
| AnimManager | **ninth header** `precompiled_anim.h` (short's with AnimBlendAssocGroup.h, List.h, Quaternion.h, AnimBlendHierarchy.h and AnimBlendAssociation.h ahead of AnimManager.h; standing approval (2)); AtomicModelInfo.h first (FAKEMATCH #4435) | 5 → 0 |

## Measured

On #4431's branch merged with main 94947346d (what b9529eff7 has, but its LICENSE) against this change on it, as #4431 was measured (seq2, `build.py --link-only --link7`,
bssdump, units first scored alone with fpb's u2.py):

| | main | this branch |
|-|-|-|
| build | `matches` | `matches` |
| seq2 copies out of order | 97 in 28 objects | **92** in 27 objects (5 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact exe) | 6,495 | **6,337** (-158) |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2`: all 19 count-fragile functions match at 0, windows as on main (4e6f60 -2..+0,
52fe10 -1..+2, 55a780 -0..+1, 5f8180 -2..+1, the rest -2..+2).

## Learned

- **AnimManager's run is a `.pch` order.** Its copies are CAnimBlendAssocGroup's three, AddListLink, CQuaternion::Invert,
  CAnimBlendHierarchy's setters and link pointers, CAnimBlendStaticAssociation::SetFlag, CAnimBlendAssociation's SetFlags
  and GetList, then CAnimBlock's two (4d3780-4d38b0): the records of AnimBlendAssocGroup.h, List.h, Quaternion.h,
  AnimBlendHierarchy.h and AnimBlendAssociation.h read in that order ahead of AnimManager.h's body, all precompiled.
  Quaternion.h moved there from its place in the list (with AnimBlendAssocGroup.h and List.h, not
  AnimBlendAssociation.h) already places AddListLink and Invert (5 → 3). With AnimBlendAssociation.h precompiled too the
  unit's own functions start at `ex` 0x7552, ahead of the hierarchy's last setters; 13 of 280 headers tried at the top
  (Animation, Core, Maths, Templates, ModelInfo, RwStuff) push them past: AtomicModelInfo.h, LodAtomicModelInfo.h,
  PedModelInfo.h, TimeModelInfo.h, VehicleModelInfo.h, Dummy.h, Entity.h, Pad.h, Physical.h, Sector.h, TimeCycle.h,
  Wanted.h, World.h. BaseModelInfo.h, which the file reads already, doesn't (AtomicModelInfo.h is it plus a class).
- **pathfind.obj's CPathNode accessors want their bodies after CPathFind's class, and that costs 6 symbols.** The
  original has GetPrevious/GetNext/SetPrevious/SetNext after CPathFind() and FindHashValue; in class (Android's, the
  DWARF's) they come ahead of SetCoors. Defined out of class after CPathFind (still inline in pathfind.h) they come in
  place (3 → 0, only pathfind.obj copies them), but every unit reading pathfind.h gets 6 more symbols ahead of its keys
  (parameter names in the declarations don't count): Stats 55a780 and PedGroup 5f8180 differ in the link, and against
  the compact exe they match at -6/-5 and -8..-5. Stats could pay it from eStatsCountPayment; PedGroup.cpp would need a
  58-symbol invented payment, so it's not landed (#4436, closed). Against a failing build count-windows compares with
  that build: copy deps/compact/gta_sa_compact.exe over build/gta_sa_original.exe to see the shift.
- **Not landed:** MemoryMgr's CStack<int, 16> members don't move for an explicit instantiation of the three after
  freeAlignPC (#4351's area). phones' four CAnimBlendAssociation copies come with phones.h, which reads
  AnimBlendAssociation.h ahead of nullsub_234; neither precompiled_anim.h nor its Quaternion.h move changes phones or
  replay. Entity's CRect::Add: Rect.h at the head of precompiled_vtimer.h pushes Timer.h's records past Entity's window.
  Radar's operator+ (Vector2D.h's own order, a shared header read by every unit). CustomBuildingDNPipeline,
  carai, Building, AEDataStream as in #4431's journal.

## Gates

On the final tree (main 545fb66e8 + this branch), each run on its own: build.py `matches`; gta_sa.exe and gta_sa_original.exe start 23343eaae1b8ec10, gta_sa_normal.exe equals config/gta_sa_normal.sha256; `try-func.py --all` 0 failed; `build.py --nonmatching --link-only` built; check-relocation.py 0 bytes differ with no pointer to explain them; `link7.py --nonmatching --check` exit 0; `gen-ide.py --check` and `check-build-tools.py` exit 0.

Kit: `~/.cache/gtasa-maintainer/fpc/`.
