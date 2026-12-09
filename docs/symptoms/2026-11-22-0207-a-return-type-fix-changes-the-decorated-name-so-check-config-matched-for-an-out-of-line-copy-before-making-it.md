# A return-type fix changes the decorated name, so check config/matched for an out-of-line copy before making it

Family: tools

**Symptom:** libGTASA's DWARF and Android's text give a member function another return type than ours, a pointer for
our reference, say. cl gives every caller the same code, but `build.py` stops with "cl drops a static function nothing
here calls". The exe has an out-of-line copy of the function, matched under the old decorated name, and the new return
type changes that name. `CPedIntelligence::GetTaskManager` returns `CTaskManager &` here (PedIntelligence.h:929), while
the DWARF has `CTaskManager *` (PedIntelligence.h:1317) and so does Android. Its copy at 421040 is the matched row
`?GetTaskManager@CPedIntelligence@@QAEAAVCTaskManager@@XZ` (config/matched/Game/Control/carctrl.csv:58).

**Try:** before trying a return-type fix, grep config/matched and config/aliases for the function's decorated name.
If a row has it, the fix has to rename that row too. For GetTaskManager the row would become `...QAEPAVCTaskManager@@XZ`
and the four callers that are left would change with it. rsw5 left that to the maintainer and landed nothing. Unlike
top-level `const` on a by-value parameter
([11-21-0714](2026-11-21-0714-const-on-a-local-or-a-by-value-parameter-is-byte-neutral-under-cl-13-and-doesnt-change-the-decorated-name.md)),
the return type is part of a member function's decorated name, as the parameters' underlying types are. Until it's
fixed, line-diff kits need a rewrite row (`GetTaskManager().` to `->`) to splice any caller.
