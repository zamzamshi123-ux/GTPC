# A dead flag block flips which of an inlined compare's two calls cl makes first

Family: order

**Symptom:** an inline function's `a->Virt() != b.Virt()` calls the left side first in its out-of-line copy and in
most inlined copies, but one inlined copy in the original calls the right side first (the left object pointer kept in
a callee-saved register across the first call). The source is shared, so writing the `!=` the other way round flips
the other copies too; KeepIt round either call or the object pointer, a pointer local and 1-48 unused locals don't move
it.

**Try:** a dead flag block ahead of the call that inlines it, `bool bDebug = false; if (bDebug) { <one statement> }`
(no code; it numbers the later temporaries, symptom 2026-11-15-2109). In 5f8900
`CGroupEventHandler::ComputeResponseLeaderEnteredCar` one dead bitfield store right before the followers'
`pIntelligence->SetDefaultTask(pFollower, taskSequence)` made the inlined `SetTask(CPed *)` call `Task.GetTaskType()`
first and the function match (221 bytes off before), with 5f7540 (the out-of-line copy) and the rest of PedGroup.cpp,
5f8180's count included, unchanged. Tag it FAKEMATCH (#2707).
