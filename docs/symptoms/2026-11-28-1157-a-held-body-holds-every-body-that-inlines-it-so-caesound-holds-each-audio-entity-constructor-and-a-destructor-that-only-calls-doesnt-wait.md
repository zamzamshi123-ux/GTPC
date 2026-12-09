# A held body holds every body that inlines it, so CAESound() holds each audio entity constructor, and a destructor that only calls doesn't wait

Family: calls

**Symptom:** a unit's constructors all come out at the end of pass 1, after its last ordinary function, while its
destructors stay in pass 1. None of the held constructors reaches a precompiled body past its own offset. Each one
inlines another body of the unit that does. This extends
[11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md),
which names only chains of precompiled inlines. The original has this pattern in two objects:

- AudioEngine.obj: the six entity constructors at 507450-5075b0, after ResumeAllSounds, then CAudioEngine();
- AEVehicleAudioEntity.obj: CAETwinLoopSoundEntity() and CAEVehicleAudioEntity() at 4f63b0 and 4f63e0, after
  ProcessPlayerGolfCart.

The cause is CAESound's constructor (src/Game/Audio/AESoundManager.h:73), which builds two CVector members
(m_Position, m_PositionLastFrame) and so inlines the precompiled `CVector() {}`, at our `.pch`'s offset 0x33fe:

```cpp
CAESound() { m_pPhysicalEntity = NULL; }
```

A unit that parses AESoundManager.h before about 0x33fe bytes of its own IL holds CAESound() by the offset rule. Every
body that inlines it waits too: CAEAudioEntity() (a CAESound member), every entity constructor, CAETwinLoopSoundEntity(),
CAudioEngine() and CAEVehicleAudioEntity(). They come out in definition order. ~CAESound is declared and defined
out of line, so a destructor only calls it and stays in pass 1. The original's other readers (garages, player, Ped,
watercannon and weather) parse AESoundManager.h after enough IL, and their entity constructors are in pass 1.

hld4's black boxes on the real cl 13 (`/O2 /Gy /GX /MT /J`, a real `/Yc` and `/Yu` `.pch`, zsrv's scratch
`fm/hld4/t`, `kit/pchbb.sh`; aud128 reran h1-h4 line for line and added h5-h7 in `fm/aud128/t`) use a `pch.h` that
holds only `struct V { float x, y, z; V() {} };`. The unit for h1:

```cpp
class S { public: int bank; V pos; V last; void *ent; S() { ent = 0; } ~S(); void SetD(float d) { pos.x = d; } };
class A { public: void *ge; S scratch; A() {} ~A() {} virtual void U(S *, short); };
class X : public A { char c; public: X() { c = 0; } ~X() {} virtual void U(S *, short); };
class E { public: X x; int n; E() { n = 1; } ~E() {} int F1(); int F2(); };
E ge;
int E::F1() { return n + 1; }
int E::F2() { return n + 2; }
```

| test | change from h1 | `.text` order |
|-|-|-|
| h1 | | ~A ~X V() ~E F1 F2, then **S() A() X() E()**, `_$E` |
| h2 | a struct with 12 inline bodies ahead of S | V() S() A() ~A X() ~X E() ~E F1 F2: nothing held |
| h3 | `struct M { V p; int b; }` array in X | as h1, with **M()** held too (its offset is low) and `??_H` in pass 1 |
| h4 | S holds `V*` members, so it builds no V | S() A() ~A X() ~X E() ~E F1 F2: nothing held |
| h5 (aud128) | 20 padding inline bodies between S and A, so A, X and E are past V()'s offset | V() ~A ~X ~E F1 F2, then **S() A() X() E()**: held through three levels |
| h6 (aud128) | h5 with A holding an `S*`, and a global `S gs` | everything in pass 1 but **S()** |
| h7 (aud128) | `inline int W(int k) { S s; ... }`, `inline int W2(int k) { return W(k) + 1; }`, then `F0`, `F3` (returns `W2(k)`), `F4` | V() F0 F4, then **S() W W2 F3** |

So the hold spreads by inlining, at any depth and from any offset (h5), into plain functions as well as constructors
(h7). A body that only points at the held class doesn't wait (h4, h6). How a call to a held body behaves is in
[hld5's predictor file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md):
it waits only when the callee is an out-of-line function of the unit that waits itself.

**Try:** where the original holds a run of constructors that ours doesn't, look for one body they all inline, and for
the precompiled body it reaches. Then find which include line brings that body's header in first, and check Android's
file for it. #4320 (hld4, d1f5cfb50) did this with include lines alone:

- AEVehicleAudioEntity.cpp's `#include "AESoundManager.h"` moves to the top, as Android's first include
  (AEVehicleAudioEntity.h) brings it first;
- AudioEngine.cpp gets AEFrontendAudioEntity.h first, for the hold (Android has AudioEngine.h first, which ours can't,
  for MIN_HORIZONTAL_ACCEL);
- AEScriptAudioEntity.h and AECollisionAudioEntity.h come in as new lines, and AEGlobalWeaponAudioEntity.h moves, all
  ahead of AudioEngine.h, in the order of the original's destructor run at 506b20-506cd0.

The hold line alone takes AudioEngine.obj 7 → 3 and the three lines alone 7 → 5 (hld4's correction, #3750
[7238209777](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238209777)). Together they give 0.
On its own base (7c3740ae2) seq3 went 314 → 305, own functions 16 → 15 (CAEVehicleAudioEntity() at 4f63e0) and
strict byte-exact 16,182 → 16,424, with 0 lost. The 64-shift cwprobe maps were identical. aud128 (#3750
[7238737678](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238737678)) graded the lines:

- the two first-include moves are backed, by the original's holds and Android's first chain;
- AEScriptAudioEntity.h and AECollisionAudioEntity.h are copies-only lines, the #4315 kind. PC's AudioEngine.h already
  brings both, but the unit uses both classes, and two of the original's runs back the order: the destructors at
  506b20-506cd0 and the held constructors at 507450-5075b0;
- AEGlobalWeaponAudioEntity.h is Android's own line, placed by the same runs. Android's list is alphabetical, so its
  order is weak evidence.

The copies-only lines are a question for the maintainer. One case is left on the other side of the rule: cheat.obj's
SetOrientation (439a80), which the original holds and ours doesn't. Its cheat.cpp would have had to parse Placeable.h
about 11 KB earlier than ours does, and Android's cheat.cpp has no line that brings it in earlier (hld4, hld5).
