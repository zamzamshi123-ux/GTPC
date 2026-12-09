# A ?: passed to an inline setter turns a later lea's register; an else-if with a store per arm doesn't

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** one `lea r, [esp + N]; push r` (a local's address passed by reference) is eax in ours and edx in the
original, right after a two-way choice whose arms each store a value to the same member, and the rest of the
function is the same. Seen in `CTaskComplexKillCriminal::ControlSubTask` (68e950, TaskPolice.cpp): the evacuate
event's response type, then the first `AddEvent(event, false)`.

**Try:** if the choice is a `?:` passed to an inline setter (`event.SetResponseTaskType(GetWeapon() ? A : B)`), write
it as `else if (GetWeapon()) event.Set(A); else event.Set(B);`. cl still folds the two stores into the same
`neg / sbb / and / add` and one store, but the `?:`'s front-end temporary (`$T<n>`, prio 32, eax in the allocator's
`colour` lines) is gone, and the lea after the join takes edx as the original's does. This matched 68e950 (two bytes).
