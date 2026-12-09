# 2026-11-09: CTaskComplexFacial's CreateNextSubTask and CreateFirstSubTask match (#266)

**Done:** the drafts of `CTaskComplexFacial::CreateNextSubTask` (690dc0) and `CreateFirstSubTask` (690f30) compare byte for
byte once out of their `#ifdef`, as they stand, and are accepted. Their old comments ("not worked through", "74 bytes
differ") no longer held and are gone.

**Learned:** compiling every game draft with `NONMATCHING` defined and comparing it found eight that matched; four still
match on their own (these two, `IsEntityWithinAnySearchLight` and `CPad::Update`). The Radar traces only matched with
other drafts compiled too.

**Left:** the rest of #266, as before.
