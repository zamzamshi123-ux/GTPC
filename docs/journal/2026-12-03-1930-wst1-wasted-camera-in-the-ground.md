# 2026-12-03: the WASTED camera stuck in the ground, PC's own bug, fixed under GTA_FIXES (#4741, wst1)

**Done.** Reproduced the gray WASTED screen with the original Compact exe (23343eaa) on real Windows and D3D9 (the
Windows laptop, Intel HD 630, 1280x1024, the user's gta_sa.set), with no hook: the game started as it is, a save loaded
through the menu, and CJ killed again and again with the suicide cheat (SZCMAWO) typed into the game's window, walking
a few seconds between deaths, with weather cheats, every 100 ms of each death captured from the screen. 4 of 28 deaths
showed it, all at County General hospital's walkway, where the respawns are: the whole WASTED sequence is one flat
colour (gray in rain, brown in the evening, teal at night: the fog colour of the hour), with only an edge of some
geometry, until the fade. Neither CJ nor the ground is drawn.

Then a non-matching build (LINK, cl 13) with a local logger in `CCam::ProcessPedsDeadBaby` (never committed) and the
same walk: the same death on the same steps of the walkway went gray, and the log says why:

```
spine 2021.883 -1428.291 12.893  ground 12.900  los 1 at 12.900  src z 12.900 (for all 343 frames)  near 0.150
```

**Learned.**
- CJ fell back across a step, and his spine bone ended 7 mm under the step's collision. The dead camera starts 2 m
  over the spine, then `AvoidTheGeometry` casts a line from the spine (its target) to the camera. The triangle test is
  two-sided (`CCollision::ProcessLineTriangle` takes any sign change), so the line hits the step at its start and the
  camera goes there, to ground level. From there the rise test (`TestSphereAgainstWorld` 0.2 m over the camera,
  radius 0.3) and the waft test both touch the ground, so the camera stays for the whole sequence, looking down at
  what's under the world: nothing, so the clear colour (fog), plus the underside of anything that goes deeper (the
  planters' walls).
- In the other 13 logged deaths the spine was 0.10 m over the ground, the line was clear and the camera rose about
  10 m as usual.
- So it's PC's own, not the ports' or the IDE builds': where it happens depends on where the body comes to rest
  (steps, kerbs), which is why earlier runs on flat ground (lx35, lx41, lx47's 230 deaths) never had it.
  The user's description ("ground gray, peds fine") doesn't quite match what these captures show, where nothing but
  the fog is drawn. A camera on a slope or a step edge may see some peds over the ground; that wasn't captured.

**Decided.** Fixed under `GTA_FIXES` (docs/decompiling.md's table): a line from 0.25 m over the spine down to it, with
`AvoidTheGeometry`'s flags, finds a surface over the spine and lifts the spine 0.1 m over it, so the avoid line starts
above the ground. Tested on the laptop with `build.py --nonmatching --fixes` and the same walk: the same death on the
same steps (spine lifted from under 12.80 to 12.90) now rises like the others, and CJ is seen on the steps from above.
The matching builds don't change. The IDE projects' Normal configuration defines `GTA_FIXES`, so the user's VS2005
Normal build gets it.

**Next.** If the user still sees a gray world with peds drawn, a screenshot would tell whether it's this.
