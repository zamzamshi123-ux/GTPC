# 2026-12-04: the parts models have that PC never moved move, and engine parts stop with the engine (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's extra animated components and its engine parts fix (SilentPatch for GTA SA, MIT, by Silent,
used with his permission): the Phoenix's hood scoop, the Sweeper's brushes, the Newsvan's dish, the Beagle's and the
Stuntplane's extra flaps, and BF Injection's, Bandito's and Hotknife's engine parts with the engine off, rewritten as
plain source under `GTA_FIXES` in `CAutomobile::PreRender` and `CPlane::PreRender`.

**Cause, in our source.** The models have frames for these parts (read from the install's `gta3.img`, in place,
nothing copied) that PC finds but never moves:
- phoenix: `misc_a` (`CAR_MISC_A`), its hood scoop; sweeper: `misca`/`miscb`, its brushes (found once the hierarchy
  typo fix accepts those names for `misc_a`/`misc_b`); newsvan: `misc_a`, its dish. `CAutomobile::PreRender` has no
  case for these three models.
- beagle: `elevator_r` turns, its other elevator half is the frame named `gear_l` (`PLANE_GEAR_L`), which doesn't;
  stunt: `aileron_l`/`aileron_r` turn, its upper wing's `misc_a`/`misc_b` (`PLANE_MISC_A`/`B`) don't.
- `CAutomobile::PreRender` turns BF Injection's `CAR_MISC_A`/`CAR_MISC_E` and Bandito's and Hotknife's `CAR_MISC_E`
  by the time step times 0.5 (throttle) or 0.3, whether the engine runs or not: a parked one's engine kept turning.

**The change.** Under `#if defined(GTA_FIXES)`:
- the engine parts' step is the time step with `bEngineOn`, else 0;
- at the end of `CAutomobile::PreRender`, as SilentPatch does after it: the Phoenix's scoop is reset from the model's
  own frame and turned about X, opening by 0.1 a step to 1.3 with the throttle and then fluttering (sin of the time
  over 70, times 0.13), closing by 0.05 a step without (its angle kept in `PropRotate`, which the Phoenix doesn't
  otherwise use), engine on only; the Sweeper's brushes turn by 0.3 a step about Z, opposite ways, engine on, when
  driven, physical or simple; the Newsvan's dish turns round by 0.05 a step (its heading in `GunOrientation`), when
  driven, physical or simple;
- at the end of `CPlane::PreRender`: the Beagle's `PLANE_GEAR_L` takes `PLANE_ELEVATOR_R`'s rotation, the
  Stuntplane's `PLANE_MISC_A`/`B` take `PLANE_AILERON_L`/`R`'s, each keeping its own position.

SilentPatch's list also has boat radars and the Dodo's flaps: those are frames with typos in their names, in the
hierarchy typo PR.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
