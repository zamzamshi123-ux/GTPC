# 2026-12-04: model frames named with a typo are found (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's hierarchy typo fix (SilentPatch for GTA SA, MIT, by Silent, used with his permission): the
DFT-30's wheel, the Dumper's suspension, the Uranus's tail lights, the Sweeper's brushes, the boats' radars and the
Dodo's elevator, rewritten as plain source under `GTA_FIXES` in `CClumpModelInfo::FindFrameFromNameWithoutIdCB`.

**Cause, in our source.** `CClumpModelInfo::SetFrameIds` and `CVehicleModelInfo::PreprocessHierarchy` look up each
name of the vehicle frame tables (`carIds`, `truckIds`, `boatIds`, `planeIds` in VehicleModelInfo.cpp) with
`FindFrameFromNameWithoutIdCB`, a case-blind compare with each frame's name. Some of the game's own models name the
frame otherwise, so it's never found. Read from the install's `gta3.img` (in place, nothing copied):

| model | table | model's frame | what PC did |
| --- | --- | --- | --- |
| dft30 | `wheel_lm_dummy` | `wheel_lm` | no middle left wheel |
| dumper | `transmission_f`, `transmission_r` | `transmision_f`, `transmision_r` | the suspension (MonsterTruck.cpp's `SetTransmissionRotation`) didn't move |
| uranus | `taillights`, `taillights2` | `tailights`, `tailights2` | the tail light coronas at the car's origin, inside it |
| sweeper | `misc_a`, `misc_b` | `misca`, `miscb` | no brushes to turn |
| predator, tropic | `boat_moving_hi` | `boat_moving` | the radar didn't turn (`CBoat::PreRender` turns `BOAT_MOVING` on these two and the Reefer, whose frame is `boat_moving_hi`) |
| dodo | `elevator_r` | `elevator` | the elevator didn't move |

**The change.** Under `#if defined(GTA_FIXES)`: the compare also accepts these model names for the table's names, as
SilentPatch's list has them. Every other name compares as before. The Sweeper's brushes are found now; turning them is
the extra animated parts PR.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
