# wl12a: dead flag blocks on split members and late temps (557530, 4165b0, 7086b0)

Worklist-12 items 1-3, the "dead block reading a split member renumbers it" inference (CC4) tested.

- 4165b0 CCollision::TestSphereTriangle MATCHED (byte for byte, accepted; the crack's patched range holds the same
  bytes) with two dead flag blocks, FAKEMATCH #2721. The gap was entirely C2 numbering: the four first dot products sum
  x, z, y only with vec's and the axes' y/z members past the rank wrap, and the last edge's fOnAxis/fToLineDist need
  their subtraction temps' 64N mod 10000h above fDeltaA/B's ranks. Grid of end-block x else-block sizes: only 1+5 was
  exact; single blocks reach 4 at best. dual.py: not dual (VC10 4 bytes off Steam's `likely` 414c50).
- 557530 CRope::Update: 10 -> 2 masked. The inference holds: a dead read of the members right after Normalise renumbers
  them by first read. A second block of eight dead SetMoveSpeed calls before the Remove() test pushes RopeBaseSpeed.y/z
  past 2048 + WeightSpeed's numbers. Left: the matrix blend's lea (scheduler; dead code inside the blend doesn't move
  it) and GapZ's slot (frame). Kept as a draft with the probes.
- 7086b0 CShadows::CastShadowEntityXY: 19 -> 2 masked with a dead `pFromList[Point].z` read at the top of the first
  edge's loop (wl11's rank model satisfied for all four list x sums and the second edge's fxch). Left: two integer
  base/index orders (plane read: array temp's [tv+0] rank must beat Tri*10's; bunch copy: C*12's temp mod 1024 > 238).
  Draft, probes kept with notes.

Symptom: 2026-11-15-2350-a-dead-flag-block-renumbers-split-members-and-late-temps.md. Scripts in the worktree's
build/w12/ (var.py runs variant specs: logging compile, commute lines, rank-drafts count).
