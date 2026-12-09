# A loop bound written constant-first renumbers C2's temporaries with no code of its own

Family: order

**Symptom:** a matched function needs an invented dead block (a false debug flag's `if`) only for its nodes, which
number C2's temporaries so that a later expression is laid out as the original's; without it the function is a few
instructions off with nothing else to change. `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900) needed
FAKEMATCH #2707's `bool bDebug = false; if (bDebug) { ... }` so the inlined SetTask's compare calls
`Task.GetTaskType()` first (8 masked instructions, 221 bytes, without it).

**Try:** turn one integer loop bound or relational compare round, `CONST > i` for `i < CONST`. cl 13 ranks a relational
integer compare's operands itself (#2375), so the compare's bytes don't change, but the tree is numbered the other way
and the temporaries after it move. In 5f8900, any ONE or TWO of the three `for (i = 0; i < CPedGroupMembership::LEADER;
i++)` loops written `CPedGroupMembership::LEADER > i` match with the dead block gone; all three (or none) are 8 off
again, so it's a numbering count, not a style. Found by cfirst's sweep (`build/cf/padrun.py`: drop a function's pads
and dead debug blocks, then flip each compare and truth test to constant-first one at a time) over 24 matched functions
with pad or dead-block FAKEMATCHes (CVehicle::FlyingControl only in part, CBike::ProcessControl not run): this was the only one that went back to 0. The order is still tagged, as Android
writes the bound on the right and libGTASA unrolls the loops, so no row decides.
