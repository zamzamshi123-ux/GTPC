# 2026-12-04: the flamethrower, spray can and extinguisher fire as often at every frame rate (GTA_FIXES, fps2, #4956)

Part of #4427, item 18 of #4956's list: a player reports the spray can and the extinguisher stop working above
200 fps. The reference for these fixes is 25 fps (the user's choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) gives CJ a spray can with 5000 rounds at
Grove Street, lets the game's own camera follow him, holds the target button from 1 s and fire from 2 s, and logs
his ammo every frame. The frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own rate.
Same code as PC. Rounds used a second, seconds 3-6:

| rate | PC | fix |
| --- | --- | --- |
| 25 fps | 24.3 | 24.3 |
| 30 fps | 29.3 | 24.6 |
| 140 fps | 120.3 | 25.0 |
| 300 fps | 233.7 | 25.0 |
| uncapped (~1400 fps) | 500.0 | 25.0 |

A spray can picked up holds 500 rounds: 20 s of spraying at 25 fps, 4 s at 140 fps, 1 s uncapped ("stops working").

**Cause.** `CWeapon::Fire` gives the three area weapons no firing timer (`bUseTimer` false, `m_nTimer` set to now),
so the gun task fires them every frame they're held. Each `FireAreaEffect` adds a `CShotInfo` shot, and `Fire` takes
a round. A shot does the work: `CShotInfo::Update` gives each one a damage event on a ped it reaches (spray can,
extinguisher) or a fire (flamethrower), paints a tag 8 alpha (`CWorld::SprayPaintWorld`) or puts a fire out. So the
ammo, the damage, the painting and the extinguishing a second all go with the frame rate, and the 100 shot slots
fill up at high rates. The flamethrower's creeping fire (1 in 4 shots) too.

**The change.** Under `#if defined(GTA_FIXES)`: `FireAreaEffect` adds its shot (and the flamethrower its creeping
fire) only on a frame that starts a new 40 ms of the game clock (`time / 40` differs from the last frame's), and
`Fire` takes those weapons' round only then: 25 a second at every rate, as at 25 fps. `DoWeaponEffect` still runs
every frame, so the spray's particles follow the aim as before. Other weapons are untouched.
