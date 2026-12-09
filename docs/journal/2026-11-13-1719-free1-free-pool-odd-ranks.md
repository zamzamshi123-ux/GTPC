# 2026-11-13: free1, the free draft pool's odd ranks; PositionPedOutOfCollision matches

## Done

Built the free pool: every `nonmatching` row on origin/main 5c9ded51b (188) whose chunk issue had no comment naming its
address since 10:25 UTC, minus Camera.cpp and the units of the two open PRs (#2299, #2300): 47 drafts. Ranked them by
the s24 sequence diff (`helpers/s24/sd.py`, ties by bytes then address) into
`/home/owner/.cache/gtasa-pc/nearmiss/free-pool.txt`; free1 took the odd ranks, free2 the even ones. Worked, closest first:

| rank | address | function | result |
|---|---|---|---|
| 1 | 486720 | `CTheScripts::ReadObjectNamesFromScript` | note: it's the allocator (JumpTo takes eax on a tie) |
| 3 | 612f90 | `CPopulation::ChooseCivilianOccupation` | note: two more ends that keep a branch |
| 5 | 6af420 | `CAutomobile::PlaceOnRoadProperly` | note: the rear HeightFound range is a spill split |
| 7 | 470510 | `CScriptResourceManager::RemoveFromResourceManager` | everything but SecuROM's bytes now (`<= 0`) |
| 9 | 4dfe30 | `CAEBankLoader::readAudioStreams` | note: NextOffset coloured before pSound |
| 11 | 809780 | `FrameSyncHierarchyRecurseNoLTM` | note: the flag clear's block decides it |
| 13 | 75eed0 | `_rpD3D9GetVertexShader` | note: low coloured before index |
| 15 | 710d50 | `sub_710d50` | note: the first vertex store is a CSE'd address |
| 17 | 6b9250 | `CBike::ProcessControl` | note: 6-10 symbols short; 22 bytes with a probe |
| 19 | 5e0820 | `CPed::PositionPedOutOfCollision` | **matches** (FAKEMATCH #2303) |
| 21 | 63e990 | `CTaskComplexEnterCar::CreateNextSubTask` | note: where the rotation starts |
| 23 | 606ba0 | `CPedAcquaintanceScanner::AddAcquaintanceEvent` | note (read only) |
| 25 | 4c4570 | `CAtomicModelInfo::SetupVehicleUpgradeFlags` | note: loop forms don't keep the first test |
| 27 | 40cba0 | `CStreaming::RequestModelStream` | note: the ebx/ebp pair in the colour log |

## Learned

- `CPed::PositionPedOutOfCollision`'s car-node `operator-` stays out of line with two nested tests that fold away
  (`if (bUseNodes && !ResultCarNode.IsEmpty())` inside `if (!ResultCarNode.IsEmpty())`). One level, or a folded term in
  the comparison's own `if`, does nothing. That extends symptom 2026-11-11-1642.
- An unsigned count tested `<= 0` compiles to `xor ecx, ecx; cmp ecx, edx; sbb al, al; inc al`, which looked like a
  SecuROM rewrite in 470510 (new symptom). 470510 now differs only where `--equivalent` refuses SecuROM's sequence for
  `cmp esi, -1`.
- `mov r1, [r2 + G]; lea r2, [r2 + G]` (the load ahead of the pointer it reads through) is what cl emits when the
  address's base register is reused for the pointer. Matched code has it for every `x[i].m += k`
  (`CCheat::MoneyArmourHealthCheat`). So in 486720 it's an allocator difference, not a missing statement.
- CBike::ProcessControl: the x term at 6bc27f is `$T40773+0`'s split number (4152 ranks 0x0700, under ms_fTimeStep's
  0x07c0). 6 to 10 initialised dummies fix it and the length; the third wheelie chain then needs a bracket. The cause in
  the source (Android's fSpeedMag, the twice-inlined ProcessControlInputs' locals) is still to find.
- The s24 `sd.py` doesn't normalise relocated `[reg + disp]` operands or `mov reg, imm32` addresses, so drafts with many
  absolute references (6b9250, 40cba0) rank lower than they should. The ranking is still fine for picking.

## Next

- 6b9250: try Android's folded locals ahead of fDotProd's statement until the dummy count is met naturally.
- 470510: a tools change so `--equivalent` takes `push eax; mov eax, imm; cmp reg, eax; lea; pop eax`.
- #2303: find a natural two-level form for 5e0820's car node test.
