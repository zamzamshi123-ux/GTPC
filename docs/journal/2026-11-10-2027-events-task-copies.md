# 2026-11-10: eight task destructor copies under Events.cpp

**Done:** the deleting destructors of `CTaskSimpleSay`, `CTaskSimplePause`, `CTaskSimpleCower`, `CTaskSimpleScratchHead`,
`CTaskSimpleUseAtm`, `CTaskSimpleOnEscalator` and `CTaskComplexUseClosestFreeScriptedAttractorRun`/`Sprint` (48e4c0 to
4b88e0), from the compiled files that already emit them (EventHandler.cpp, TaskCar.cpp, TaskAttack.cpp, TaskBasic.cpp).

**Learned:** listing every compiled file's unrecorded symbols (`try-func.py <file>` with no address) and trying each against the
named asm functions of the same class and kind (constructor, destructor, `??_G`, method) found 26 inline copies that match as
they are, across ten chunks.

**Next:** the others go in by their own chunks.
