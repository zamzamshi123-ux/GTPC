# A NULL returned with its own `xor eax, eax` on one path is a store on that path

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a result variable starts as `NULL` (`xor edi, edi` before the switch) and most paths return it from its
register, but one case returns a constant `xor eax, eax` (often shared with a failed `new`'s), even where that case has
reused edi for something else. Android's form, where the case just `break`s, sends that case through the variable's
register too. `CTaskComplexDie::CreateNextSubTask` (6301e0) and `CTaskComplexWaitForBus::CreateNextSubTask` (632940,
which loads FindPlayerPed's result into edi in that case and still returns 0).

**Try:** a `pNextSubTask = NULL;` in that case before its `break`. The allocator log shows why: the store starts a live
range of its own for that path (three `_pNextSubTask$` nodes instead of two), whose value is the constant, so the path
returns the constant and the `merge tail` of the block log joins it with the failed `new`'s `return NULL`. cl doesn't
split the initialiser's range like that by itself, so the store is the original's, not a FAKEMATCH (#1751). Where a
redundant store only changes which register a value gets (#1751's ComputeEventSourceType, UsePairedAttractor,
AffectSecondaryBehaviour) the asm doesn't show the store itself, and this doesn't apply.
