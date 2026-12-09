# cl 13's later passes walk held items in definition order, so a later pass's Clone run gives the header's class order and a held `??_G` gives its constructor's place

Family: calls

**Symptom:** in a unit with held functions (Task units above all), the original's later-pass run interleaves inline
`Clone` copies, `??_G`/`??_E` copies and held own functions in an order ours doesn't have, though each item is right on
its own. TaskFlee.obj's original has seven Clones, two `??_E`, then CTaskComplexFleePoint's CreateFirstSubTask
(65d100) and CreateNextSubTask (65d150), then five more `??_E`; before #4252 ours had the two own functions ahead of the
Clones. [11-27-0958](2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)
left this as "a model of the pass-2 queue order, not yet made".

**Try:** read the later passes as lp1's model (2026-11-27, #4252; black-box units on the real cl 13 from deps/vc7,
`/O2 /Gy /GX /MT /J`, no `.pch`; zsrv's scratch `fm/lp1/t`, outputs in `fm/lp1/tests.txt`), re-derived and refined by
aud108 (`fm/aud108/t`, #3750 7218648128):

- **Held functions come out pass by pass, and each pass walks the held list in definition (IL) order.** One released
  earlier in the same pass counts as compiled for the ones after it.
- **Each held item keeps its own place in that walk:** an own function at its definition; a held inline copy (a
  `Clone`, any header or in-class inline) where its body is parsed, not where it's first referenced; a generated
  `??_G`/`??_E` at its anchor's place, even when it's made in one pass and only ready in the next (it isn't appended).
- **Copies aren't grouped** ahead of or behind own functions: they interleave by place.
- **The anchor is the first function in definition order that stores the vtable.** That's usually the constructor,
  but an out-of-line destructor defined ahead of its constructor is the anchor, and then `??_G` comes out in pass 1
  right after the destructor (aud108's c1, c3; cp4's v2 for pass 1). Every pair #4252 moved is constructor then
  destructor, so the refinement changes none of its conclusions.

```cpp
// b3 (lp1): which order does pass 2 use?
int g(); int X(); int Y(); int k();
int h1() { return X() + x[0]; }      // waits on X (ready in pass 3)
int h2() { return Y() + x[1]; }      // waits on Y (ready in pass 2)
int k() { return g() + x[5]; }
int Y() { return g() * 2 + x[2]; }
int w() { return g() + x[3]; }
int X() { return k() * 5 + x[4]; }
void z() { x[6] = 2; }
int g() { return x[7]; }
```

| test | what it tests | `.text` order |
|-|-|-|
| b3 | definition order against the order the blocking callees complete | z, g, k, Y, w, X, h1, h2 (completion order would put h2 right after Y) |
| b5 | held own h0, class D with an in-class Clone, held h1, `D::D`, `D::~D`, h2 | D(), ~D, g, h0, Clone D, h1, `??_GD`, h2 |
| b9 | `??_GP` made in pass 2 (the held ctor compiles), `~P` held to pass 3 | g, P(), k, h0, ~P, `??_GP`, h3 |
| a2 | TaskFlee's shape: classes P, Q, R with in-class Clones, P::F held and defined after ~P | ... Clone P, Clone Q, Clone R, `??_GP`, P::F, `??_GQ`, `??_GR`, the original's TaskFlee run |
| c2 (aud108) | ctors in pass 1 with held h0, h1, h2 between, in-class Clones | Q(), ~Q, P(), ~P, g, Clone P, Clone Q, h0, `??_GQ`, h1, `??_GP`, h2 |
| c3 (aud108) | c2 with `~Q` ahead of h0 and `Q::Q` after it | `??_GQ` in pass 1, right after `~Q` |

**What it lets one read off the original:**
- **A later pass's Clone run is the header's class order.** Of the 104 out-of-place items in 22 Task objects on
  cbc20fef2, 30 were Clones in another class order than the original's, and all 30 agree with libGTASA's DWARF class
  order (TaskAttack 8, TaskCar 6, TaskGoTo 4, TaskSecondary 4, TaskCarAccessories 3, TaskJumpFall 2, TaskGangs 2,
  TaskSeekEntity 1).
- **A `??_E` among held own functions gives where its constructor was defined among them.** Pass 1 can't show that:
  any slot between two pass-1 functions gives the same pass-1 order, which is how earlier passes could hoist
  constructors with the same bytes. 11 of the 104 were this: our constructors sat above the previous class's held
  functions, and the DWARF puts them after (TaskAttack 8, TaskPolice 2, TaskThreatResponse 1).

**#4252** (lp1, merged as add19b81e; audited by aud108, sound) moved whole definitions only: in the `.cpp`s to their
libGTASA DWARF places (TaskFlee's FleePoint pair, now TaskFlee.cpp:72 and :80, ahead of CreateSubTask :111, as
libGTASA's TaskFlee.cpp:163/:176 ahead of :222; TaskAttack's eight ctor/dtor pairs; TaskThreatResponse, TaskPolice,
TaskCar, TaskGangs and TaskPlayer), and four headers' classes to the DWARF's class order (TaskAttack.h,
TaskCarAccessories.h, TaskSecondary.h, TaskJumpFall.h; the first two are Android's order too, the last two aren't,
and there the DWARF's class starts and the copy order agree, which is stronger than #4239's copy-order-only case).
On 8641f8c4c → add19b81e (aud108): seq3 866 → 826, own 18 = 18, `.text` in place 0x3c4e78 (90.43%) → 0x3ca53e
(90.94%), `.rdata` 0x40ba8 → 0x40e78 (89.97% → 90.21%), objects at the original's address 726 → 730, pairreg 27
fixed and 0 regressed, every count-fragile function at shift 0. TaskAttack's room moved -31..+2 → -14..+32, from
TaskAttack.h's class order alone (bisected), and the joint room stays -9..+14.

Unexplained so far: TaskCollisionResponse's four (TaskAnims.h's HitFromBehind/HitWall `??_E` and `??1` come after
TaskCollisionResponse.h's Clones in the original) and TaskAnims' `~CTaskComplexPlayHandSignalAnim`, held in the
original only. A nit for readers of #4252's header comments: their `:NNN` are each class's first member declaration
(usually Clone), not the class's `DW_AT_decl_line` (CTaskSimpleFight's comment says :162, its Clone; the class is at
libGTASA's TaskAttack.h:150). The order is the same either way. Kit: zsrv's scratch `fm/lp1/kit` (dwinv.py and
dwfix.py for a `.cpp`'s definitions against the DWARF, hdrcls.py for a header's class order) and `fm/aud108/kit`.
