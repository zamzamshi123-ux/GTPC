# A region edge one node off can be a macro's brackets inside an inlined helper

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a long vector block has the original's instructions and frame, and from one point on a call's pushes are
woven into the x87 code a step later than the original's (`fmul st(1); push ebx; fld ...` against the original's
`push ebx; push ebx; fmul st(1); push ebx; fld ...`). `CCam::Process_DW_PlaneCam1` (51c760), 68 bytes, at the second
line-of-sight test after `src += targetUp * planeAirWaveFloating * waveHeight`. The forms of the statements round the
difference that two passes tried had changed nothing or made it worse.

**Try:** read the logging compiler's capped regions (82 `sched node` lines, symptoms 2026-11-13-0353 and -0442) and work
out which way the original's edge is before changing anything. Ours started its last region at `fmul st(1)`, so that
`fmul` and the first push issue in cycle 0. The original has two pushes ahead of the `fmul`: the `fmul` wasn't ready in
cycles 0 and 1, so its predecessor, the `fstp` ahead of it, is in the same region. The original's edge is therefore one
node EARLIER, which means one node MORE ahead of it (the regions are cut from the block's start), not one fewer. The
node was in the inlined `WaveFunc`: Android's `CMaths::Sin(tBig * PI / 180.0f)` written with the file's macro,
`CMaths::Sin(DEGTORAD(tBig))`, whose own brackets are one `#615`. `WaveFunc`'s own code (50e260) is the same either
way. `Process_DW_PlaneCam2` (51cc30) inlines the same helper and showed the other half: it was 18 bytes off at its
region edge BEFORE the helper, with two bracket pairs an earlier pass had added (`right *= (1.0f - t); fwd *= (1.0f -
2.0f * t);`, 71 to 18 bytes). With the macro's node in, one of those two pairs is one too many, and with either one
removed both of its edges are the original's (match). So a bracket that brought a block closer without matching it can
be standing in for a node that belongs somewhere else in the block: count again once the real one turns up.

Removing a node moves an edge later and adding one moves it earlier. Getting that the wrong way round costs a round
of variants: `float tBig = x / dx * freq * 360.0f;` (one named float fewer) took PlaneCam1 from 68 to 76 bytes with the
`fmul` and the `fld` both ahead of the first push.
