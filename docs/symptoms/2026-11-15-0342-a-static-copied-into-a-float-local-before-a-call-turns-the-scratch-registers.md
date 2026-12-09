# A float local set from a static BEFORE a call takes an integer register and turns every scratch register after it

Folded into docs/decompiling.md#scratch-registers on 2026-11-15.

Family: locals

**Symptom:** the original copies a static float into a stack slot with an integer register just ahead of a call
(`mov edx, [static]` ... `mov [esp+50h], edx`, then `call`), and loads the slot after it. Ours loads the static
straight into the x87 after the call, and from there on every scratch register is one turn off (eax, ecx, edx where the
original has ecx, edx, eax). Seen in `CProjectileInfo::Update` (738b20): the super missiles' `Friction =
CMaths::Pow(D, CTimer::GetTimeStep()); Accel = A;` (Android's order, with Android's unused A and D made the statics).

**Try:** the assignment from the static ahead of the call (`Accel = A; Friction = CMaths::Pow(D, ...);`). The local's
value has to live across the call, so cl stores it to its slot at once, and as a plain 4-byte copy it goes through the
next scratch register, which turns the rest of the function's register choices back (158 -> 17 masked lines: the
matrix stores, the collision test, the target/matrix in ebx/ebp, the flare's loads and a Magnitude's term order all
followed). When a whole tail of a draft is "a turn of eax, ecx, edx off", look for one integer move the original has
and ours lacks just ahead of where it starts, and for a statement that could be written before a call instead of after.
