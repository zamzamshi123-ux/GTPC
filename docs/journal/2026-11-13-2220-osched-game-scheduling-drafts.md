# 2026-11-13: cl 13 drafts off by scheduling or branch shape (osched)

**Done**

- `CAEPedAudioEntity::HandleFootstepEvent` (4e13a0) matches: each bank switch's VIRTUALLY_PLAYING case is an empty
  statement falling into PHYSICALLY_PLAYING's cancel (symptom 2026-11-13-2220). Found with three-line test files: the
  block's order (`push 0; mov ecx; push 30`) was already set before scheduling by the `merge sunk` of the two copies.
- `CAEVehicleAudioEntity::ProcessDummyJet` (501960) and `ProcessPlayerJet` (501650) match with the ratios' casts
  bracketed, `((float)vp.ThisAccel) / 255.0f` (symptom 2026-11-13-2221). Bracketing only the brake's cast is enough
  for ProcessPlayerJet; bracketing the quotient isn't, at any depth.
- Left as they were, with no code change:
  - `CSprite::Set4Vertices2D` (70e1c0, 70e2d0): the original issues each vertex's `xor edx, edx` later than ours (its
    priority comes from every later edx write in the region). Neither `(float)(double)x` nor an inline taking
    `const float &` adds a node to a pure copy, so the region's node count can't be probed this way.
  - `CTrailer::SetupSuspensionLines` (6cf1a0): pFrame declared at the top (with or without `= NULL`), the matrix
    copied from `m_aCarNodes[20]` first, the declarations reordered: still 25 bytes.
  - `IsEnvirinmentMappingSupprted` (5d8980) and `GetMovieMedia` (4e7990, claimed by another agent within 6 hours)
    weren't worked.

**Learned**

- When an instruction pair's order is already fixed in the block (the `sched node` order), look at the block layout
  log before the scheduler: a `merge sunk` can reorder the copy it keeps.
- A `#615` node can sit between two x87 instructions of one expression: a bracketed cast puts one after the `fild`.

**Helpers** (in the worktree's `build/osched/`): `lc.sh` (logging compile), `regs.py` (helpers/rgn's, plus `--occ N`
for a function's Nth sched block and `--cyc` for the cycle lines), `map.py` (lines the original's instructions up with
a region's nodes and prints the original's issue order), `vr.py` (variant runner over try-func).
