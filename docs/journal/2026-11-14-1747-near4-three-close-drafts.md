# 2026-11-14: near4, the three closest drafts after steam3

**Done**
- 430050 `CCarCtrl::GenerateOneRandomCar`: the onscreen Dist test is `Dist > (CMaths::Max(170.0f,
  (float)ExtendedRemovalRange) * GenerationDistMultiplier) ||`, as libGTASA's row 1606 shows (its three columns fit
  this text at the depth's offset, -14; Android's text is -6, -6, -5). It fixes the `add esp, 8` before the fcomp but
  shifts every C2 temporary by one, which turns two `FindNodePointer(FromNode)` sums round: the same masked count, 43
  bytes against 48. A probe with one more front-end symbol (or three) fixes those and the Density loads, leaving only
  SetCoors.z's `mov ecx, ebp`.
- 436540 `CCarCtrl::UpdateCarOnRails`: notes only. DirVec2's operand order needs the seed's temporary past link2's
  mod 1024, so 62-74 fewer temporaries ahead of the wobble; they move in pools of 32, and nothing natural removed two.
- 72cae0 `CWorldScan::ScanWorld`: notes only. The left edge's last difference is the order of two `merge sunk`
  cross-jumps; read `1075353a` and its caller in C2 for the rule.

**Learned**
- Temporaries move in pools of 32 (symptom 2026-11-14-1747-c2-temporaries-*); a pointer load's rank depends on its
  number mod 4, so one node turns it round.
- `merge sunk` runs in instruction order and its walks go through labels (symptom 2026-11-14-1747-sunk-*).
- line-diff's depth offset can tell a cast from a bracket: count the characters missing ahead of a column as well as
  between two.

**Next**
- 430050: a natural source of one more front-end symbol (or three) in GenerateOneRandomCar, then SetCoors.z's
  `mov ecx, ebp`.
- 436540: what in the original has two pools (64) fewer temporaries ahead of the wobble.
- 72cae0: what kept the i == iHighestY arm's jump from merging on the jump optimiser's first pass.
