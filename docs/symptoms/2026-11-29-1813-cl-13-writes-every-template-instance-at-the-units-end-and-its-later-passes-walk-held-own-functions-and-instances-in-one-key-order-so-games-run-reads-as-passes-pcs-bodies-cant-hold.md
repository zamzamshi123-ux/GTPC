# cl 13 writes every template instance at the unit's end, and its later passes walk held own functions and instances in one key order, so Game's run reads as passes PC's bodies can't hold

Family: calls

**Symptom:** an object's template copies (`std::vector` and allocator members, `CStack<>`, `CPool<>`) are in the
original's order among themselves, but some of the unit's own functions sit between them in the original and ahead of
them in ours. Game.obj is the case: the original has `deallocate`, `_Ptr_cat` and `_Destroy` at 53c4d0-53c4f0 and
`destroy` at 53c540, with own functions between the levels; ours has them all after DrasticTidyUpMemory (843 image
bytes). The class-template files
([11-27-0958](2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md),
[11-27-1530](2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md))
give the order inside the template batch, not how own functions mix into it.

**Try:** read the run with tpl's rules TI1-TI4 (#3750
[7258887293](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7258887293); zsrv's scratch
`fm/tpl/t`, 20 real cl 13 black boxes, `/O2 /Gy /GX /MT /J`, with `-p` a real hdrstop `.pch` made the way build.py
makes the game's, `kit/bb.sh`):

- **TI1. Every template instance is written at the unit's end**, whatever names it first: own code wherever it's
  defined (a1-a4), a called `.pch` inline (p5), an explicit instantiation in the unit (n3, p3) or in the `.pch` itself
  (p4). That covers function templates and `std::` members as well as class-template members. Nothing is instantiated
  into the `.pch`: the `.pch` and no-`.pch` compiles give the same order (p1 = a2, p7 = n7). A `.pch` inline that uses
  a template and that nothing calls makes no instance at all (p6).
- **TI2. Instances are keyed after every own body, in breadth-first instantiation order** from what the unit names.
  In Game: `clear`, `_Tidy`, `vector::_Destroy`, `deallocate`, `_Destroy_range` (3 arguments), `_Ptr_cat`,
  `_Destroy_range` (4), `destroy`, `_Destroy`, il-dump's keys 448680 to 486012. Class order is T2 of 11-27-0958
  (p7/n7: `vector<int>`, needed first, ahead of `vector<float>` in every pass).
- **TI3. An instance waits exactly like an own body** (the F and S holds): one that inlines an instance not compiled
  yet goes to a later pass. So the end of pass 1 holds only the leaves, and a chain comes out one level per pass.
- **TI4. Later passes walk everything held, own functions and instances alike, in key order**, compiling each as soon
  as what it needs is done (b1: a held `f2` and its caller `f3` come out in the same pass). Held own functions have the
  smaller keys, so each later pass has its own functions ahead of its instances. a2:

  ```cpp
  #include <vector>
  struct CTask;
  extern int g;
  void f5();
  struct A { static std::vector<const CTask*> v; static void S() { v.clear(); } };
  void f1() { g = 1; }
  void Shut() { A::S(); }
  void f2() { f5(); g = 2; }
  void f3() { g = 3; }
  void f4() { f5(); g = 4; }
  void f5() { g = 5; }
  ```

  gives `f1 f3 f5 | deallocate _Ptr_cat _Destroy | f2 f4 | destroy | _Destroy_range(4) | _Destroy_range(3) | _Destroy
  | _Tidy | clear | A::S | Shut`, which is the shape of the original's Game.obj. This is the later-pass walk of
  [11-27-1301](2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md)
  with instances in it.
- **A side finding (B1):** a call through a **block-scope** declaration, `void f3() { void f2(); f2(); }`, neither
  holds the caller nor inlines the callee (b2, b6: f3 in pass 1, the `call f2` kept). With a file-scope prototype f3
  waits and inlines f2 (b3-b5). It is byte-neutral only where the callee wouldn't be inlined anyway, and nothing uses it.

**The predictor.** pred3's sim3 already does all four, since il-dump's keys put the instances at the unit's end: Game
and MemoryMgr are 0 against ours (tpl's scratch copy `fm/tpl/sim`, gain 0). Template instances are 1,273 of the 25,781
functions. Their misses against ours are 51 of 316: 48 are `CTaskComplexSeekEntity<T>`'s virtual members in 11 units
and 3 are `std::length_error`/`logic_error`'s generated members. Leaving template virtuals out of the vtable groups
(TPLVT=skip) made it 333, worse. Against the original they're 20 of 281, and only Game's 2 are in the image.

**Game.obj, read as passes:** pass 1 ends `... TidyUpModelInfo2, CanSeeOutSideFromCurrArea, CanSeeWaterFromCurrArea`
and the leaves `deallocate _Ptr_cat _Destroy`; pass 2 is TidyUpMemory, EmptyGameFunction, `destroy`; pass 3 is
ShutDownForRestart, InitialiseWhenRestarting, DrasticTidyUpMemory, `_Destroy_range(4)`; passes 4-9 are the rest of the
chain up to `CPedAttractor::Shutdown` and `CGame::Shutdown`. So the original **held** TidyUpMemory and
EmptyGameFunction one pass and the other three two passes. Android's definition order (theirs, Android's Game.cpp:461-1057)
explains the pass-3 group once TidyUpMemory waits: its callers ShutDownForRestart and InitialiseWhenRestarting come
above it, and Android's DrasticTidyUpMemory calls `TidyUpMemory(false, false)` (theirs, :948). But nothing in PC's
bodies can wait: TidyUpMemory (src/Game/Core/Game.cpp:648) calls FindPlayerPed and two D3DPools functions,
DrasticTidyUpMemory (:809) only the D3DPools pair, and EmptyGameFunction (:660) is a bare `ret`. So the original's text
had references the bytes don't show, or EmptyGameFunction isn't an own function. **No backed form.** Android's order
alone (scratch `s/g1.cpp`) puts 3 own functions out, worse.

**Measured, invented, for a ruling** (scratch `s/g2.cpp`, `kit/uc.py` with the real flags and `.pch`): Android's
definition order (InitAfterLostFocus after FinalShutdown, EmptyGameFunction after TidyUpMemory) plus three dead
references, `if (0) TidyUpMemory(false, false);` in DrasticTidyUpMemory (Android's call), and
`if (0) CanSeeOutSideFromCurrArea();` in TidyUpMemory and in EmptyGameFunction. Game.obj's copies out 4 → 0, own 0 → 0,
every function's bytes and relocations the same as main's object (`kit/secbytes.py`). Each reference is needed, and the
current order needs a fourth, so this is the smallest. About Game.obj's 843 image bytes, not measured through a LINK 7
image (Game.cpp is one of WP5's files). It would be FAKEMATCH under its own cleanup issue if the user wants it.
MemoryMgr's `CStack<int,16>` rows follow the same rule (they're the pass-1 tail; the original's CMemoryHeap
GetMemorySize/GetBlockSize/GetBlockId come after them because they were held, theirs at libGTASA's MemoryHeap.h:126-129),
under the existing #4351; QuadTree's `CPool<CQuadTreeNode>` rows follow InSector, which waits on a `.pch` body.
