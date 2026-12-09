# An implicit virtual destructor nothing else refers to is written right after `??_G`, and a waiting anchor brings its whole group, so sim4 predicts our order but for 116 of 25,780

Family: classes

**Symptom:** a class's virtual destructor `??1X` comes right after `??_GX` in one unit and at its own definition place
in another (CTaskSimpleNone's is after `??_G` in TaskGoTo and TaskCar, at its key in script, PedGroup and
taskallocator). Or a waiting vtable group's members come out partly in pass 1 and partly with the anchor. vtx's group
rule
([the vtable group file](2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md))
left "`??1` after `??_G` sometimes, in definition order other times" open, and pred3's sim3
([the merged predictor](2026-11-29-1046-the-merged-order-predictor-gets-318-units-exact-and-its-search-of-every-backed-definition-order-finds-one-gain-which-a-count-window-blocks.md))
missed 302 placements against our own objects, most of them in these groups.

**Try:** res's six rules (#3750 [7259460021](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259460021),
the fleet note on #3751 [7259460355](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7259460355);
zsrv's scratch `fm/res/t`, real cl 13 `/O2 /Gy /GX /MT /J` with a `/Yc` `pch.h` and `/Yu`, `kit/bb.sh -p`):

- **R1.** An in-class or implicit virtual `~X` is written right after `??_GX` when nothing the unit emits other than
  `??_G`/`??_E` refers to `~X` in the IL. A body that inlines `~X` counts as referring to it, and then `~X` is written at
  its own key. d1:

  ```cpp
  struct T { int t; T() { t = 0; } virtual ~T(); virtual T* Clone() const = 0; virtual int Type() const = 0;
             virtual int Simple() const { ext(1); return 0; } };
  struct L : T { int d; L(int x) : d(x) {} virtual ~L() {} virtual T* Clone() const { return new L(d); }
                 virtual int Type() const { ext(2); return 7; } };
  void own1() { ext(10); }  T* make() { return new L(3); }  void own2() { ext(11); }
  ```

  gives `??0L, Clone, Type, ??_GL, ??1L, own1 ...`; d3 adds `int local() { L l(4); return l.Type(); }` (which inlines
  `~L`) and gives `??0L, ??1L, Clone, Type, ??_GL, own1 ...`. On our objects (`kit/r1.py`) every virtual class with a
  `??_GX` fits: 61 of 61 predicted at their key, 194 of 194 after `??_G`. The 41 misses are non-virtual classes such as
  `CPool<>`, whose `??_G` belongs to a `delete` user, not a vtable.
- **R1A.** Such a `~X` is never the group's anchor: it's written after the group, so it can't open it (PedAttractor's
  10 attractor classes).
- **R2.** When the anchor waits, every member it brings, including those parsed after it, comes right after it in that
  round: pass 1 didn't know they were needed when it passed their keys. r2a:

  ```cpp
  int helper();
  struct L { int x; L() { x = helper(); } virtual int f() const { ext(1); return 1; }
             virtual int g() const { ext(2); return 2; } virtual ~L() { ext(3); } };
  void own1() { ext(10); }  L* make() { return new L; }  void own2() { ext(11); }
  int helper() { ext(12); return 3; }  void own3() { ext(13); }
  ```

  gives `own1, own2, helper, own3, ??0L, f, g, ??_GL, make` (sim3 had f and g at their keys in pass 1); r2b, where the
  constructor doesn't call helper, gives `??0L, f, g, ??_GL, own1, ...`. **R2G:** `??_G` joins that group even where
  sim3 had it wait, as it can't be compiled before its vtable is needed.
- **R3.** A member parsed after an earlier group's anchor stays at its key in that group; a later derived group can't
  take it (CBaseModelInfo's As*Ptr bodies, parsed after `~CBaseModelInfo`, which CAtomicModelInfo()'s group had pulled
  in).
- **R4.** A member that stores its own vtable (a Clone() that inlines the constructor) isn't the anchor unless
  something refers to it directly (TaskSeekEntity's CTaskComplexLeaveAnyCar, whose real anchor is a template's
  ControlSubTask).
- **R5.** A member that waits and would come ahead of its later-round anchor goes right after the group (members,
  `??_G`, the R1 destructor), in key order. r5a: `inline int held() { return helper2() + 1; }` called by L's virtual `f`
  and by an own `useheld()` gives `own1, helper, helper2, own3, held, ??0L, g, ??_GL, f, make, useheld`.
- **R6.** "Needed" is known up front only through IL references from roots, never through a vtable. Roots are bodies
  defined in the `.cpp` (virtual or not), bodies with no definition site that aren't vtable members (generated,
  implicit), and unnamed bodies (initialisers). An inline reached only from vtable members is compiled right after the
  first function that calls it out of line. r6a: `inline int rec(int n)` (recursive, so not inlined), called only by
  `N::run()`, gives `own1, own2, ??0N, run, rec, ??_GN, ??1N, make`, though rec's key is the file's first; r6c, which adds
  `void own2() { ext(rec(5)); }`, gives rec first. Treating the `.cpp`'s own virtual definitions as non-roots too made it
  1,118 against ours.

**The predictor.** `fm/res/kit/sim4.py` (command line, as sim3.py) on `lib4.py`, each rule with an env switch (R1, R1A,
R2, R2G, R3, R4, R5, R6; `=0` turns one off). Run with `source fm/res/kit/env.sh; python3 fm/res/kit/sim4.py fm/res/k
fm/res/l7/base/real.map fm/res/l7/base/emu.map [--unit ST] [--json OUT]`. The system libclang is now 23.1.6, so use
res's `kit/attr.py` and `fm/res/ast` (pred4's attr.py still names 23.1.4 and fails). On 40e36f73d, all 368 cl 13 units,
25,780 functions:

| | against ours | against the original | units exact on ours | on the original |
|-|-|-|-|-|
| sim3 (pred3) | 302 | 278 | 318 | 291 |
| **sim4** | **116** | **204** | **337** | **300** |
| ours against the original | 156 copies, own 4 | | | |

No unit gets worse on either count. One rule off at a time (against ours / against the original): R1 252/263, R1A
157/225, R2 154/223, R2G 133/217, R3 137/211, R4 134/204, R5 118/205, R6 127/205; all off is sim3 exactly. Biggest
units, sim3 → sim4 against ours: PedAttractor 23 → 0, TaskCar 21 → 9, EventHandler 19 → 6, TaskSeekEntity 18 → 4,
TaskGoTo 16 → 2, script8 16 → 4. sim3's three `--vt` regressions are gone (ModelInfo 10 → 0 and VehicleModelInfo 6 → 0
by R3, script 6 → 3). The 116 left are mostly F/S rounds in the `CTaskComplexSeekEntity<>` families (script8-10,
TaskGangs, TaskCar, TaskPartner, TaskPolice, train), CTaskSimpleCarDriveTimed in PedGroup and script10, and OctTree's S
chains (`kit/cls.py` lists them).

**What it changed in the searches:** nothing new. pred3's definition-order search on lib4 still finds only Camera's
count-blocked Syphon move, and pred4's include search on lib4 finds the same copies-only set as sim3 does on today's
main (carctrl's two, inside #4372, and taskallocator's PedGroup.h, dropped). So the "used up" verdicts for definition
orders and single include lines stand, now on a model that misses 116 placements instead of 302.

**The next step is running** (res2, zsrv's scratch `fm/res2-result.txt`, not finished when this was written): sim5
adds six rules T1-T6 for the template families and OctTree, 116 → 24 against ours and 203 → 174 against the original on
767b6635f. One of them is a reader bug, not a compiler rule: il-dump's IL has line records (`O\x01` and a line number),
and a line number whose byte is 0x26 was read as a reference (`&` and a number), which gave TaskCar's
CTaskTimer::IsOutOfTime a false wait. Every IL reader that scans for 0x26 has it (lib3, lib4, pchrec, ilrec).
