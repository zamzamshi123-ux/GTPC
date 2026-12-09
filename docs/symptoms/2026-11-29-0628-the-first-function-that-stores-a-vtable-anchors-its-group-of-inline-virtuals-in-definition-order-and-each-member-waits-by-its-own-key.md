# The first function that stores a vtable anchors its group of inline virtuals in definition order, and each member waits by its own key

Family: classes

**Symptom:** a class's inline virtual bodies that only its vtable reaches come out in an order neither the class's slot
order nor the unit's definition order explains. Some come late, in a later pass's run, or after `??_G`. Events.obj,
the Task units, Vehicle and Bmx are full of these.

**Try:** place them with vtx's group rule (#3750
[7250794051](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7250794051); zsrv's scratch
`fm/vtx/t`, 24 real cl 13 black boxes, `/O2 /Gy /GX /MT /J` with a real `/Yc` + `/Yu` `.pch`). It builds on
[the vtable at its first store](2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md),
[the virtual inlines in body order](2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)
and [the later pass's Clone run](2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md).

- **The anchor** is the first function, in emission order, that stores the vtable: an out-of-line constructor or
  destructor, or the copy of an in-class one. An implicit constructor is written right before its first user (c5).
  Then come the vtable, the group's inline virtual bodies, and `??_G`. A held anchor takes the whole group to its
  round (a6).
- **The group is in definition order, not slot order.** c6 declares `s1`-`s3` as slots 1-3 in A and defines them in
  B as `s3`, `s1`, `s2`:

  ```cpp
  struct B : A {
      B();
      virtual int s3() { ext(3); return 3; }
      virtual int s1() { ext(1); return 1; }
      virtual int s2() { ext(2); return 2; }
  };
  void own1() { ext(10); }
  B::B() { x = 1; }
  void own2() { ext(11); }
  ```

  gives `own1 B() ??_7B s3 s1 s2 own2 ??_GB ??1B`. The base's inline virtuals that the derived vtable uses come with
  the derived anchor, base bodies first (c1), unless the base's own anchor came out earlier (a2, b1, b4).
- **Out-of-class bodies:** one parsed after the anchor comes out at its own place, and one parsed before it at the
  group's end. a5 has `inline int A::f1()` above `own1` and the constructor, and `A::f2` below `own2`:
  `own1 A() ??_7A f3 ??_GA f1 own2 f2 own3`. f1 stays in pass 1 even when `??_G` waits (f1:
  `own1 A() ??_7A f1 f3 f2 own2 ~A own3 ??_GA`). A body something calls directly stays at its parse place (c2).
- **Each member waits by its own key, not the anchor's time** (e3, e5, e6). An in-class virtual that refers to an
  out-of-line function of the unit waits a round, even when that function was compiled before the anchor. So
  `Clone() { return new C(a); }` always waits. In e3, with `C::C(int)` and `C::~C()` defined below:
  `own1 C(int) ??_7C f1 ~C own2 own3 Clone ??_GC`. Waiting members come out in key order, ahead of a waiting `??_G`.
- **`??_G`** waits when the destructor is out of line and defined after the anchor (c1, e2, e3, f1), or implicit, and
  then `??1` comes right after it (b4, c6). It's in the group when the destructor is in class or defined before the
  anchor (b3). An in-class destructor that `??_G` doesn't inline is written right after `??_G` (a2, c3).
- **`??_E`:** a `delete[]` of the class makes the vtable use `??_E`, written right after that first `delete[]` user,
  not in the group (a4, b2; [the scalar-deleting rule](2026-11-23-0709-only-a-units-first-delete-of-a-class-waits-for-its-scalar-deleting-destructor.md)).

**The predictor.** vtx added the rule to hld5's sim.py
([hld5's file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md);
scratch `fm/vtx/kit/sim.py --vt`, `vt.py`; IL of 38 units, 7,982 functions, on 57c29bc18). Predicted against the
original's order, the functions out go **602 → 113**, and against ours **1,005 → 219**. Events 179 → 1, TaskAnims
13 → 0, Bmx 24 → 1, Vehicle 46 → 7, TaskBasic 87 → 17, TaskCarAccessories 59 → 9 (against ours). It also fixes hld5's
inline set, which missed copies LINK drops from the object. Most of what's left is in-class virtual destructors: cl
writes `??1` after `??_G` in some classes and in definition order in others, and "destructors last" gave 224, so it's
left out. Combined with imp2's generated-member rules over all 368 units (pred3's scratch `fm/pred3/kit/sim3.py`, IL
on cbb43827c; #3750 [7251980590](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251980590)), the
prediction against the original goes 808 → **281** functions and the units it gets exactly as ours 287 → **318**.
Three units get worse: ModelInfo 0 → 10, because vt.py finds no vtable store in `??1CBaseModelInfo` and misses the
base's anchor, VehicleModelInfo and script.

**Applied:**
- **TaskAnims** (`~CTaskComplexPlayHandSignalAnim`, src/Game/Task/TaskAnims.cpp:576, 61bdf0): the predictor gives our
  order exactly, so the original's difference is outside the group. A probe that makes
  `CStreaming::RemoveAnimations` wait gives the original's order: see
  [the wrapper file](2026-11-29-0628-the-callers-never-hold-a-precompiled-wrapper-only-its-own-il-can-so-no-text-of-pathfind-places-removepathregion-and-no-streaming-h-difference-explains-its-wait.md).
- **Vehicle GetHeightAboveRoad** (src/Game/Vehicles/Vehicle.h:385): the original has it at the end of the CVehicle
  group, after VehicleDamage, which is where an out-of-class body parsed before the anchor goes (f1). libGTASA (theirs)
  has it in the class (decl_line and rows at their Vehicle.h:565), so that form isn't backed. lst found no `.cpp`
  lever either (#4365).
- **Bmx** FindWheelWidth and BlowUpCar (src/Game/Vehicles/Bmx.h:34, :37; 6c0550/6c0560): the original writes them a
  round late, in key order, ahead of the waiting `??_G` (6c0570), the e5/e6 pattern. But `return 0.07f;` and `{}`
  refer to nothing, so no rule holds them. libGTASA (theirs) has all four in the class at their Bmx.h:42-45, so no
  backed form exists.
