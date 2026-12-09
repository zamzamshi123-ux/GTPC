# 2026-12-04: a fixed vehicle's parts go back as they were (GTA_FIXES, from SilentPatch, spE, #5007)

**Done.** SilentPatch's `CAutomobile::Fix`, `CPlane::Fix` and `FuckCarCompletely` fixes (SilentPatch for GTA SA, MIT,
by Silent, used with his permission): the tow hitch, the plane props, Rumpo's bumper and Bandito's moving part,
Rhino's extra wheels and the panels after an explosion, rewritten as plain source under `GTA_FIXES`.

**Cause, in our source.**
- `CAutomobile::Fix` goes through nodes `CAR_DOOR_RF` to `CAR_MISC_E` and sets each one's matrix to its own
  translation (`matrix.SetTranslate(matrix.GetTranslate())`), so no rotation. A part the model has turned (Rumpo's
  front bumper, Bandito's moving part) was bent once fixed.
- It resets `BouncingPanels[0..3]`, but there are `NUM_BOUNCING_PANELS` (3): the fourth write (0x6ac + 3 * 0x20 =
  0x70c) is `ChassisDoor.m_fOpenAngle`'s low half. Panel 0 is the tow truck's (`CAR_MISC_B`) and the tractor's
  (`CAR_BOOT`) hitch, which the constructor sets up, and Fix reset it, so the hitch stopped swinging.
- `HideAllComponentsAtomicCB(VEHICLE_ATOMIC_DAMAGED)` shows every undamaged atomic, the Rhino's middle wheels
  (`CAR_WHEEL_LM`/`RM`) too, which its constructor hides: a fixed Rhino had two more wheels.
- `CPlane::Fix` doesn't reset the bouncing panels `CPlane::VehicleDamage` sets on the rudder, elevators and ailerons,
  so a fixed plane's moving parts kept flapping.
- `CDamageManager::FuckCarCompletely` progresses both bumpers three times and then sets `m_Panels = 0`, every panel
  intact again, so `BlowUpCar`'s `SetBumperDamage` found the bumpers intact and they never swung loose or fell off.

**The change.** Under `#if defined(GTA_FIXES)`: Fix copies each node's matrix from the model's own clump
(`CClumpModelInfo::GetFrameFromId`), falling back on PC's form when the model has no such frame; resets the 3 panels,
from 1 for a tow truck or tractor with its hitch node; and for the Rhino resets the extra wheels' positions and hides
the middle wheels again, as its constructor does. `CPlane::Fix` resets the 3 panels, from 1 for the Vortex (its
constructor's panel 0). `FuckCarCompletely` leaves `m_Panels` as it is.

SilentPatch's changelog also has "plane doors don't corrupt after the plane has been fixed". That was a skip of
`CPlane::Fix`'s no-doors block, which SilentPatch itself took out in 2025 as a regression (it gave the Vortex invisible
doors), so there's nothing of it to port.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
