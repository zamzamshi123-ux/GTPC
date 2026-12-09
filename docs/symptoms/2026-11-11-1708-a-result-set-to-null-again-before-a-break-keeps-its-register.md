# A result set to NULL again before a `break` keeps its register while the cases return directly

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a `CreateNextSubTask` or `CreateSubTask` with `CTask *pNextSubTask = NULL;`, a switch and `return
pNextSubTask;` at the end. The original zeroes a register (edi, or eax) before the switch and returns it after the
switch or from the default, but returns each case's `new` (or NULL) straight from the case, a failed `new` sharing a
case's `xor eax, eax`. Android's form, `pNextSubTask = ...; break;` in each case, sends every result through
`mov edi, eax` to one return, and returning in the cases lets cl fold the variable to 0 and drop the register. Seen in
`CTaskComplexDie::CreateNextSubTask` (6301e0), `CTaskComplexWaitForBus::CreateNextSubTask` (632940) and
`CTaskComplexUsePairedAttractor::CreateSubTask` (638d30), each with many arrangements of returns and breaks tried in
its draft's comment.

**Try:** Android's form, with `pNextSubTask = NULL;` added before the `break` of the case that doesn't set it (the
die/drown types, the bus's ENTER_CAR_AS_PASSENGER case, TASK_FINISHED). All three matched, and of 36 to 54 forms
compiled for each (every case as a `break`, the NULL store and `break`, `return NULL`, `return pNextSubTask`, each
result assigned, returned, or both), nothing else did. It isn't Android's, so it's tagged (#1751).

**Seen as well with an int:** `CEventSource::ComputeEventSourceType` (4abac0) keeps EVENT_SOURCE_UNDEFINED's 0 in ebx
from before its first call and returns it (`mov eax, ebx`) when the source ped is no player, with constants for the
threat, friend and player ends and its own `xor eax, eax` when there's no source ped. An `int iEventSourceType =
EVENT_SOURCE_UNDEFINED;`, an else-if chain assigning the three types in the ped test, `else iEventSourceType =
EVENT_SOURCE_UNDEFINED;` after it and one `return iEventSourceType;` matched; without that `else` it's 45 bytes off, and
it was the one match of 16 forms. So when the original keeps a constant in a callee-saved register and returns it on
one path only, look for a variable initialised to it and stored again on another path.

A sweep of every Peds, Task, Event and Ragdoll draft with a local initialised to NULL, false, 0 or -1, storing it again
before each `break;` (one at a time, and all), matched nothing else.
