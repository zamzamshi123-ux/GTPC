# 2026-11-19: dat4, four game files' `.data` from Android's definitions (#2746)

The headers declared these globals, but nothing defined them, so the asm had their values. Each now has Android's
definition, with its value, at Android's place. try-func.py on each file: 0 failed.

**Done:**
- **Population.cpp:** `PedDensityMultiplier` (1.0f), `m_AllRandomPedsThisType` (-1), `MaxNumberOfPedsInUse` (25),
  `NumberOfPedsInUseInterior` (40) and `m_TranslationArray[33][3]`. Together they are the file's whole `.data`,
  8d2530-8d26d0. The asm's `GangPedsGrp` and `unk_8d2690`-`unk_8d26c0` are labels inside the array.
- **Renderer.cpp:** `ms_lodDistScale` (1.2f), ahead of `ms_lowLodDistScale` as in Android's source.
  `data-rows.py --grow` moved the row from 8cd804 to 8cd800.
- **TaskBasic.cpp:** `CTaskSequences::ms_iActiveSequence` (-1) is the file's only `.data` (8d2e98).
- **Pad.cpp:** `bSniperAimWithRightStick` (true) is the file's only `.data` (8cd782).
- `data-rows.py data` placed these sections, and also ModelInfo.cpp's `.CRT$XCU` entry `$S2` (8a4594), which main
  had made ready. Five asm/data files are gone:
  - `008d2530_ZN11CPopulation20PedDensityMultiplierE.asm`;
  - `008cd800_ZN9CRenderer15ms_lodDistScaleE.asm`;
  - `008d2e98_ZN14CTaskSequences18ms_iActiveSequenceE.asm`;
  - `008cd782_ZN4CPad24bSniperAimWithRightStickE.asm`;
  - `008a4594.asm`.

**Left (looked at, not done):**
- rpmatfx.c defines its free-list parameters already. The file has a draft, though, and data-rows.py places a
  file's own section only when the file has no draft.
- pathfind.cpp's `EmptyNodeAddress` and World.cpp's snooker table CVectors have constructors.
