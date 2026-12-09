# 2026-11-09: task inlines listed under Events.cpp, copies other files emit (#36)

**Done:** 20 functions of #36 are inline copies of small task classes that other compiled files already emit, and each
matches its file's own copy byte for byte, so they're recorded there with no new source. From script8.cpp:
`CTaskSimpleSay`'s constructor, `Clone`, `MakeAbortable`, `ProcessPed` and destructor (48e360, 48e390, 48e430, 48e440,
48e4e0), `CTaskSimplePause`'s constructor (48e750), the destructors of `CTaskSimpleCower`, `CTaskSimpleScratchHead` and
`CTaskSimpleUseAtm` (48e900, 48e930, 48e960) and `CTaskSimpleHandsUp`'s constructor (48e970). From EventHandler.cpp:
`CTaskSimpleOnEscalator`'s constructor, `Clone` and destructor (4b8670, 4b86c0, 4b8750),
`CTaskSimpleStandStill::MakeAbortable` (4b8690), and the constructor, `Clone` and destructor of
`CTaskComplexUseClosestFreeScriptedAttractorRun` (4b8790, 4b87b0, 4b8840) and `...Sprint` (4b8850, 4b8870, 4b8900).

**Learned:** labels in the MSVC-like form `clone_CTaskSimpleSay__UAEPAVCTask___Z`, `0CTaskSimplePause__QAE_H_Z` and
`1CTaskSimpleCower__UAE_XZ` (method, constructor, destructor) are another form `c++filt` can't read. Read as
`Class::Method`, they paired with emitted symbols that compare clean. Several of the same form, for classes whose vtable
slots carry labels like `?clone@CTaskSimpleCower@@UAEPAVCTask@@@Z`, fail the name check instead and stay in asm.

**Left:** the rest of #36, as before.
