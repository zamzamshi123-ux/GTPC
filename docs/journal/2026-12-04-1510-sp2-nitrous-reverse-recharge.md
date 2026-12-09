# 2026-12-04: nitrous recharges no faster in reverse (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "nitrous will no longer regenerate faster when reversing the car" (SilentPatch for GTA SA,
MIT, by Silent, used with his permission; that fix by Wesser), rewritten as plain source under `GTA_FIXES` in
`CAutomobile::NitrousControl` (Automobile.cpp).

**Cause, in our source.** Between boosts `NitrousControl` refills the nitrous (`m_fTyreTemp` towards 1) by the time
step times `NOS_COOL_RATE` times `Max(0.25, 1 - m_fGasPedal)`: less throttle, faster refill. The gas pedal is
negative in reverse (the control code sets it to the forwardness, accelerate minus brake), so reversing at full brake
made the factor 2 and the refill twice as fast as standing still.

**The change.** Under `#if defined(GTA_FIXES)`: the factor is `Max(0.25, 1 - Max(0, m_fGasPedal))`, so reverse counts
as no throttle, as SilentPatch has it. It's already per time step: nothing frame-rate dependent changes.

**Checked** headless under wine, with `scene-hook.patch` and a scratch probe (not committed) in the
`build.py --nonmatching` exe, with and without `--fixes`: once the scene is ready the probe sets the scene's Infernus
half charged and calls `NitrousControl(0)` once at each gas pedal.

| gas pedal | PC | `--fixes` |
| --- | --- | --- |
| 1 (full throttle) | +0.00035 (time step 1.40) | +0.00031 (time step 1.24) |
| 0 | +0.00140 | +0.00124 |
| -1 (full reverse) | +0.00280: twice 0's | +0.00124: 0's |

(The two runs had different time steps; the ratios are what count.)

**Next.** #5007's list.
