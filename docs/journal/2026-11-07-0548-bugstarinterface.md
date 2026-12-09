# 2026-11-07: CBug and CBugstarInterface (#144)

**Done:** all 29 functions of `Game/Bugstar/BugstarInterface.cpp` match, from Android's source with the functions in PC's
address order (`SendMsg` and `CreateBug` last). `sub_509140` is `CBug::~CBug`, the header's inline destructor with
`ClearBugBuffer` inlined. `CBug::CBug` is out of line on PC (`508920`), so the header now only declares it and the .cpp
defines it.

**Learned:** three changes from Android were needed. `AppendData` and `RecvData` delete with no null test of their own (as in
`docs/symptoms/`). `ParseParameterLine` initialises `i` and `ti` at their declarations instead of in each branch, and
increments `i` before `ti` in its copy loops (two new files in `docs/symptoms/`). `CreateBug` inlines everything
defined before it, along with its `CBug`'s constructor and destructor, and matched with its exception funclet as written.

**Next:** more chunks.
