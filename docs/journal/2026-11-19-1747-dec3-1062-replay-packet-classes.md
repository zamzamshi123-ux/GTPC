# 2026-11-19: dec3, #1062: a class for each replay packet type

**Done:** under the maintainer's ruling of 2026-11-19, each packet type this binary's labels don't name now has a class
of its own in replay.h, named under #3299's rule with "real name unknown" comments:

- the vehicle packets: `CPacketBikeUpdate` (2), `CPacketBmxUpdate` (15), `CPacketHeliUpdate` (16),
  `CPacketPlaneUpdate` (17) and `CPacketTrainUpdate` (18). Each is derived from `CPacketVehicleUpdate`, with its own
  `Fill` and `Extract` (were `CPacketVehicleUpdate::FillBmx` and the others). Type 1 keeps `FillCar`/`ExtractCar` on
  the base;
- the ped update packet `CPacketPedUpdate` (4), with the animations kept in it as `CStoredAnimationState`
  (StorePedAnimations and RestorePedAnimations now take one);
- `CPacketCamera` (5), `CPacketClock` (6), `CPacketWeather` (7), `CPacketTimer` (9), `CPacketBulletTrace` (10),
  `CPacketMisc` (12), `CPacketDeletedVehicle` (13) and `CPacketDeletedPed` (14).

All by-offset reads and writes now use members. The only offset reads left are in the `if (bDebug)` probe of
PlayBackThisFrameInterpolation, which is #2781's. config/matched and config/aliases carry the new decorated names. The bytes are the same:
`try-func.py` on replay.cpp gives 0 failed, and so does the full build.

**Learnt:** where the classes go is decided by Camera.cpp's count windows, as replay.h reaches it. With the classes in
replay.cpp, replay.h only loses the ten derived-packet declarations, and Camera.cpp's 518500, 51a740 and 51b120 fail
(130 bytes). Extern pads at replay.h's end then had to add 18 to 20 to keep them. In blocks behind `/D` switches, measured
with `try-func.py` on Camera.cpp: the vehicle classes alone in replay.h fail 1, the ped classes alone fail 3, and
vehicle plus ped fail 2. The small packets alone, or every class, pass. Every class in replay.h is the natural form,
next to the three classes the labels name, so that's what landed.

Also seen: try-func compares against the last build's exe, so a sweep after a build that didn't match says nothing.
The first pad sweep here passed every count for that reason and had to be redone after rebuilding main's tree.
