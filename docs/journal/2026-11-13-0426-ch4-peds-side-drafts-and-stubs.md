# 2026-11-13: ch4, the Peds-side drafts and unnamed stubs (Ped.cpp, PedFight.cpp, TaskPlayer.cpp)

**Done:** the drafts and no-row functions of #23, #237 and #264.

| Address | Function | Before | After |
|---|---|---|---|
| 5e65a0 | `CPed::PreRenderAfterTest` | draft, 24 bytes | **matching** |
| 68b5a0 | `CTaskComplexKillCriminal::GetCriminal` (TaskPolice.cpp's copy) | no row | **matching** |
| 5f13e0 | `ResetDebugPedAICounters` (PedGeometryAnalyser.cpp's first function) | no row | **matching** |
| 5df000 | `CPed::sub_5DF000`, a state test with no caller and no Android name | no row | matches; a pull request of its own (Ped.h) |
| 5f1360 | `CPedIntelligence::GetMaxNumVehiclesInRange` | no row | matches; a pull request of its own (PedIntelligence.h) |
| 5e2530 | `CPed::ProcessEntityCollision` | draft, 41 bytes (stack slots) | unchanged |
| 5e0820 | `CPed::PositionPedOutOfCollision` | draft (operator- inlined) | unchanged |
| 5f0360 | `CPed::KillPedWithCar` | draft, 4 bytes longer | unchanged, notes below |
| 688a90 | `CTaskSimpleSwim::ProcessControlInput` | draft, 0x18 short | unchanged, notes below |

`PlayerControlFighter` (687530) was opx's, and `ProcessPlayerWeapon` (6859a0) is rewritten: neither touched.

**Learned:**

- A local declared ahead of a loop and assigned in it has each store kept ahead of the next load through a pointer; one
  declared in the body has its stores moved after the loads (docs/symptoms/2026-11-13-0426-a-vector-copied-*). That was
  PreRenderAfterTest's 24 bytes: the splash's `pos` and `vel` are declared ahead of the `for`. Its last 2 bytes were the
  valued-locals count, in eights: Android's three `const float` locals back, without its `bVisibleForCamera` (PC has no
  sniper distance), is the count that subtracts the shadow distance's two camera copies in the original's order
  (`$T` pointers at 1167 and 1168: the first has to be 7 mod 8).
- 68b5a0, 5f1360 and 5f13e0 came from Android's text next to their neighbours (docs/symptoms/2026-11-13-0426-an-unnamed-*).
- `CCam::ProcessPedsDeadBaby` (519250) has no pad and room for one more header symbol: with Ped.h's new declaration and
  PedIntelligence.h's new inline both in, two of its stack slots swap (its statics `startTimeDWDeadCam` and `cameraRot`
  are at 0 and 2 mod 64 on main, 2 and 4 with both). Either alone leaves it.
- KillPedWithCar: the extra slot is `$T31043`, the `pVehicle->GetPosition()` pointer of the first forward-z arm, alone at
  -116. The original keeps that pointer at `[esp+14h]`, its lowest slot, which in the draft holds `fVehicleRear`,
  `fCarRightSize`, `fDamage` and `fImpactSpeed`; the original has `fVehicleRear` at `[esp+28h]`. So it's the low slots'
  assignment that differs (ours to the original's: 0x18 to 0x28, 0x1c to 0x18, 0x20 to 0x1c, 0x24 to 0x20...), and the
  one more slot follows from it. A scratch copy of the ApplyForce call reproduces the draft's order of the argument
  stores (`fld imp.y` ahead of `mov [eax+4], edx`) for the scalar in a local, the float first, the offset in a local
  or float first, and the vector at function scope: none gives the original's.
- ProcessControlInput: the allocator takes `pPlayerPed` (prio 44) ahead of `pPad` (42), which is the `ebp`/`edi` swap;
  the original needs `pPad` first. Android's brace-less last case group changes nothing.

**Decided:** the two header changes go in pull requests of their own, as each flips pads (Ped.h: Stats.cpp's and
PedGroup.cpp's; PedIntelligence.h: PedGroup.cpp's) and this one flips nothing. `GetCriminal()` in TaskPolice.h flips
nothing.

**Next:** unit corrections for config/functions.csv: 68b5a0 to Game/Task/TaskPolice.cpp, 5f1360 and 5f13e0 to
Game/Peds/PedGeometryAnalyser.cpp. The loop-scope rule is worth a screen over the other drafts whose diff is a
struct copy's stores against its loads.
