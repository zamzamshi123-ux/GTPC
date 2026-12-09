# 2026-11-27: #3751 (rst) small causes: members at libGTASA's DWARF places, two constructors' places, and TaskPartner's direct GetTaskType uses

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone (LINK 7.0, no
emulation). Take cpo2's unclaimed small causes from its census (docs/journal/2026-11-27-1630-cpo2-*, #3751
7222686633), unit by unit, by copies per change: include order, holds across own functions, implicit members, vtable
groups, single virtuals, order inside one header, and the unexplained ones (TaskPartner's four GetTaskType copies
first). Also check cpo2's note that EventHandler's copies grew 66 → 90 after #4265.

**Answer:**
- **#4265 didn't make EventHandler.obj worse.** seq2's EventHandler.obj sequence is identical on abcba6356,
  87a1aff91 (before #4265) and 37fee43c1 (after it): the same 251 items in the same order, 62 copies out of order.
  cpo2's own `cen.py` gives EventHandler 66 on all three. The 90 is only in the kit's saved `cen-base3.json`, which
  doesn't come from `s2_base3.json` with the current `cen.py` (#3751 7223077709).
- **Landed, same bytes:** copies out of order (seq2) **624 → 609** on main b747ec54c, no object worse; own functions
  out of place 18 = 18 (`link7.py --compare`). Numbers below.

| unit | change | backing | copies |
|-|-|-|-|
| TaskPartner | the four partner tasks' constructors set `m_taskType = GetTaskType();` | **FAKEMATCH #4269**: the original's copy places | 4 → 0 |
| PedIntelligence | Events.h: `~CEventAcquaintancePedHateBadlyLit`, `~CEventSeenCop` and `~CEventOnFire` right after their constructors | libGTASA's DWARF: Events.h:1579, 1614, 2090, each right after the constructor | 11 → 8 |
| Events | PedIntelligence.h: GetCurrentEventType, GetCurrentEvent and GetNumEventsInQueue ahead of GetStaticCounter, GetSenseRange after GetEventScanner | libGTASA's DWARF: PedIntelligence.h:1404, 1405, 1407, 1417, 1432, 1449 | 15 → 11 |
| PedTaskRecord | PedIntelligence.h: HasTaskSecondary after GetTaskActiveSimplest | libGTASA's DWARF: :1362, 1374, ahead of HasEvent :1399 | 1 → 0 |
| AEDataStream | the constructor first in the .cpp | libGTASA's AEDataStream.cpp:17 (FillBuffer :46) | 3 → 2 |
| osw | CGamma's constructor and destructor defined in osw.cpp, ahead of init | PC only: the original has them at 747160 and 747170, among osw.cpp's functions right ahead of init | 3 → 1 |
| AnimBlendUpdate | AnimBlendClumpData.h: SetVelocityPtr, GetVelocityPtr, SetExtract3dVelocity and GetList in DWARF order | libGTASA's DWARF: AnimBlendClumpData.h:102-107 | 4 = 4 (the pair is in the original's order inside a run that moves) |
| Main | TimeCycle.h: SetFogRed/Green/Blue after the getters | libGTASA's DWARF: TimeCycle.h:382-384, GetFarClip :344 | 18 = 18 (the same, inside Main's stub run) |

## Why each one

- **TaskPartner's GetTaskType copies.** The original has them first in the object (681df0-681e20), in TaskPartner.h's
  class order and ahead of CTaskComplexWalkAlongsidePed's GetTargetOffset (681e30): that's where cl 13 writes a plain
  inline's copy, at its body's place, so something made a direct, non-virtual use of each. Only these four classes
  store `m_taskType`, and a virtual call on `this` in a constructor is a direct call for cl 13. With it, the copies go
  to 681df0's place and every own function's bytes and relocations are the same. Android stores the constants, and
  libGTASA's line table gives CTaskComplexPartnerDeal's store (534c02) the constructor's own line (TaskPartner.cpp:675),
  so this form has no source: it's tagged, and #4269 says what's proven and what isn't.
- **Virtual inlines come right after the anchor in body order** ([11-27-0958](../symptoms/2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)):
  the three Event destructors were last in their classes, so their copies came after the other virtuals'. The DWARF
  declares each right after the constructor, and the original has each copy right after the constructor's (5ff2c0,
  5ff3a0, 5ff760).
- **Plain copies come in body order**: PedIntelligence.h's and AnimBlendClumpData.h's members now sit where libGTASA's
  DWARF declares them relative to their neighbours, and the original's copies are in that order.
- **AEDataStream**: IUnknown's implicit constructor is written at its first user's slot, the constructor's. At
  libGTASA's place, ahead of FillBuffer, IUnknown() comes out at the head as the original's 4dc1b0 does. ISequentialStream()
  and IStream() nest and still come late (the original has them at 4dc480 and 4dc5a0, two passes apart).
- **osw**: CGamma's in-class bodies came out at the head of osw.obj, and the original has them right ahead of
  CGamma::init. Defined in osw.cpp there, they're osw.cpp's own functions at those places. Nothing calls them (the
  initialiser and its atexit thunk inline them), and every other own function's bytes are the same.

## Measured

| on main b747ec54c | main | this PR |
|-|-|-|
| build.py | matches | matches |
| copies out of order (seq2) | 624 in 129 objects | **609** in 127 |
| own functions out of place (`link7.py --compare`) | 18 | 18 |
| `build.py --link-only --link7`, bytes differ (compact / patched) | 308,552 / 304,859 | **288,340 / 284,647** |
| `.text` in place | 94.13% | 94.58% |
| count windows (-4..+4) | | EventHandler 4c2610 -4..+4, PedGroup 5f8180 -4..+1, train 6f8170 -2..+4, ControllerConfig 52fe10 -4..+4 |
| `.bss` order (bssdump, 473 objects) | | the same (0 differ) |

## Tried and dropped

- **inc's model** (`opt.py units`) on today's main, every unclaimed unit's best include order compiled (`cinc.py
  --cand`): none passes. script9, phones, TaskGoTo and TaskEmergencyServices move own functions or change their bytes;
  TaskCar and TaskAttack change `.bss` order; the rest give no copy.
- **TaskCollisionResponse.cpp with TaskAnims.h after TaskCollisionResponse.h**: WillKillPed then comes first, as the
  original's 652ed0, but 11 own functions are held (inc's finding).
- **AnimBlendUpdate.cpp with AnimBlendNode.h first**: no change, the rest are precompiled copies (AnimBlendHierarchy.h
  and Quaternion.h are in precompiled.h's closure).

## What's left, and leads

- **Bmx's FindWheelWidth and BlowUpCar** (6c0550, 6c0560) come after GetFrameOffset in the original, while
  SetUpWheelColModel and BurstTyre come right after the constructor. libGTASA declares all four in the class
  (Bmx.h:42-45, in this order), so no declaration order explains it.
- **Global objects' inline constructors that come early in the original**: CWeaponInfo() (743c30), the
  CAEAmbienceTrackManager constructor (4d6c70, which inlines Reset), CEscalator() and CEffectUserList(). Ours come at
  the end of pass 1 or later. libGTASA's definition order is ours in each, so the hold isn't a definition-order one.
- **GETANIMHIERARCHYFROMATOMIC** (handy.h) comes in the original right ahead of its one user's callback (734a10),
  after 17 own functions, as if written at its first user's slot; ours is at the head.
- **TaskCollisionResponse's ??_G/??1 of CTaskSimpleHitFromBehind and HitWall** come after the Clone run in the
  original; libGTASA's DWARF has those classes on one line each (a macro), so it can't say.
- **Inline constructors of classes with CVector members** (CPointList in cover.obj, CWeaponInfo): ours come late, the
  original's at the head. A black-box unit with the same shape but no precompiled header puts them at the head, so it's
  most likely CVector's precompiled constructor holding them: a lead for the precompiled-header work.
- **An inline constructor that calls a function defined in its own unit is held** (black-box: `A() { Reset(); }` with
  Reset in the .cpp, before or after the global, comes after pass 1; with the body written out it's at the head). The
  original's CAEAmbienceTrackManager constructor (4d6c70, Reset inlined) is at the head, so PC's didn't call Reset;
  Android's does. Only a FAKEMATCH would place it (1 copy), not done.
- CPedIntelligence's and CVehicleModelInfo's whole member orders are far from libGTASA's DWARF (13 and many adjacent
  inversions), but only the members above have copies out of order today.

Kit: `~/.cache/gtasa-maintainer/rst/` (cpo2's measure.sh and cen.py; `pairscan.py` lists same-class copy pairs out
of the original's order with libGTASA's decl_lines; `dwmem.py CLASS` prints a class's DWARF member lines;
`clsorder.py HEADER CLASS` compares a class's member order with them; `probe2.sh` compiles an edited copy of a unit
and compares own bytes).

Gates: see the pull request.
