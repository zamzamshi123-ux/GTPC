# 2026-11-13: Physical.cpp's ApplyCollision and ApplySoftCollision, the CPhysical overloads (ch3)

**Done** (#6): both big drafts match and are accepted, 13,280 bytes.

- `CPhysical::ApplyCollision(CPhysical *, ...)` (548680, 7,232 bytes). 1,177 instructions differed, about 1,000 of
  them by a stack offset only. Three source changes: the branch where only pPhysical is a ped zeroes `vecForceB.z` before the 0.01 test
  (that alone put the whole frame right), the two one-ped branches each have their own `return false` (the order of
  `mov ecx, offset AudioEngine` and the last push in their second ReportCollision), and one dead
  `CVector(0.0f, 0.0f, 0.0f);` after `vecCOMb` for the last 12 instructions of x87 operand order (FAKEMATCH #2116).
- `CPhysical::ApplySoftCollision(CPhysical *, ...)` (54a2c0, 6,048 bytes; `patched` in config/rewritten.csv, but cl's
  bytes are the compact exe's, so it's accepted, not equivalent; `dual.py` says not dual, its Steam pair being only
  `likely`). 646 instructions differed. The same `return false` in its two one-ped branches (which also gives the
  original's shared pair of ReportCollision calls for the last two branches), `z * -1.0f < 0.7f` for the other car's
  normal as in ApplyCollision, and Android's unused `TurnMassA`/`TurnMassB` given the cross product's term of each mass.
  No pad.

**Learned** (four symptom files, 2026-11-13-0407-*):

- A local Android declares and never uses names a subexpression: valuing it moves the locals count and adds a node
  ahead of the scheduler's 80-instruction regions without changing the code.
- The locals count has period 32 here, goes down when a local is removed, and class objects count more than one
  (a default-constructed CVector 2, a dead constructed temporary 18, in one place only).
- A branch's own `return false` decides the order of its last call's `mov ecx` and which tails merge.
- A member zeroed before a vector scale is stored twice, and that statement order moved a whole frame.

**Decided:**

- ApplyCollision keeps Android's mass expressions and the pad. With `TurnMassA`/`TurnMassB` as in ApplySoftCollision
  the three dot products come out right with no pad, but the door arm's `MagnitudeSqr` sum of the last branch stays
  y, z, x (6 instructions; the count is then 2, and that sum is wrong for 0 to 5 mod 32). Tried on top of them: the
  door arms with or without the local, `TurnMass` as the whole denominator with one division after the if (1,064
  instructions), one `pObject`, a shared `fSpeedAlongNormal`, `bForceSecondPedResponse` at the top. So the original
  very likely has the two locals and 16 (or 24, or minus 8) of something else; #2116 has the table.
- `colPoint.m_vecPosition` read directly (Android's ColPoint.h makes CPhysical a friend, from its DWARF) compiles the
  same as `GetPosition()` in 548680 and wasn't kept: a `friend class CPhysical;` in ColPoint.h is a declaration every
  file would gain.
- The four 16-byte stubs with no row stay in asm: `45b0d0` (`mov dword ptr [ecx+30h], 0`), `470090`
  (`mov al, [ecx+0D1h]`), `54e8c0` (`mov eax, [ecx+50h]`) and `54e8d0` (`lea eax, [ecx+54h]`) have no caller and no
  reference in the exe (scanned for `call`/`jmp` and for their addresses as data), and earlier entries
  (2026-11-12-2145, -2152) found no Android inline that settles their names.

**Next:** #2116's pad; the same pad question in `ApplyCollision(CEntity *)` (#1153), where a use for a declared local
wasn't looked for. Helpers in the session scratchpad (`ch3/`): `an.py` (try-func `--diff` with stack offsets and
relocations ignored), `sweep.py` (N probes at a marker), `var.py` (named text variants of one function).
