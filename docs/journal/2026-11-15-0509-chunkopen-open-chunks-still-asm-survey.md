# 2026-11-15: the open chunks' still-asm functions, surveyed; two copies placed (chunkopen)

**Done**
- Surveyed the 103 open `decomp-chunk` issues against origin/main 715e61f23: 128 listed functions have no
  `config/matched/` row and still have an `asm/text/` file. 15 are static initialisers (#383, #384), 2 are the linker's
  `Direct3DCreate9` thunks (#374), and nearly all of the rest are the unreferenced stubs #2498 and #2533 went through. The
  list, with what blocks each one, is in `~/.cache/gtasa-pc/nearmiss/open-chunk-asm.txt`.
- Placed two copies that the objects now emit because their only users stopped being drafts, with no source change:
  421120 `CVehicleModelInfo::IncreaseNumTimesUsed` (carctrl.cpp; GenerateOneRandomCar matched in #2544) and 509870
  `CPad::GetAmountWheelMoved` (Camera.cpp; Process_M16_1stPerson now matches). Camera.cpp's source is untouched.

**Learned**
- Scanning every object for a function with no `config/matched/` row anywhere whose bytes equal a stub's (relocated
  fields masked) finds exactly these two. The scripts are in `~/.cache/gtasa-pc/helpers/chunkopen/` (`bodyall2.py
  <stub list>`, `exe.py` reads the original exe; run them from the worktree after a full build). Worth re-running whenever
  drafts land.
- 4c5930 `CModelInfo::PrintModelInfoStoreUsage()` (empty, after `Initialise` as in libGTASA) matches, but its ModelInfo.h
  declaration (+1 symbol after `AddPedModel`) still flips shopping.cpp 49b6a0, Stats.cpp 55a780 and PedGroup.cpp 5f8180,
  so it stays in asm until something frees one symbol in all three.
- 6e52d0 `CRenPar::InterpolateAll` stays 11 bytes off: `movsx ecx, byte ptr Par2.m_FlowX` is issued in cycle 2 of the
  first scheduler region (priority 84992 = height 49, 2 succs, memory read) where the original issues it after
  `push esi`, `mov esi` and the first `fmul`, which needs a priority in (57344, 82944], i.e. a height two lower. Brackets,
  a `1.0f - I` local, operand swaps, an `Int32` cast, a named result and a pad sweep (1-50 declarations) all leave it at
  11 bytes.
- `CAESound::GetRollOffFactor` (4eef40) is emitted by Android's `Distance / GetRollOffFactor()` in CalculateVolume, but
  that form leaves CalculateVolume 73 bytes off (an earlier `add esp, 4` and the magnitude's terms in another order).

**Next**
- Re-run the scan after each batch of drafts lands. 509860/509880/509890 (`GetPedWalk`, `Enable`/`DisableControlsCamera`)
  should come back the same way once their Camera.cpp users match.
