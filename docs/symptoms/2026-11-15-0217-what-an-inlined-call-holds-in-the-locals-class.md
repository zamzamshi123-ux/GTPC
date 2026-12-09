# What an inlined call holds in the locals class, and for how long

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: calls

**Symptom:** two inlined copies (GetPosition() return temporaries, a Sqrt's argument) are ranked the other way round
from the original at one site only, and #2553's no-code probe says the original held one locals-class (c1) number more
or fewer between two sites. The front end's temporaries can't do that (they're numbered before inlining,
2026-11-15-0216); the inliner's symbols can.

**What C2 does** (cl 13.00.9466, its inliner's parameter binding at `1077287C` and the clean-up after each expansion at
`10772E40`, checked with the ida/pool kit's sym/free hooks on tiny cases; notes in
`/home/owner/.cache/gtasa-pc/ida/c1/NOTES.md`). Call sites are expanded in source order, arguments' calls before the
call they're passed to, and a callee's own inline calls while its body is being copied. For each expansion:

- Each parameter takes a c1 number, `this` first, from the free list (the last number freed) or else the pool.
- Each named local of the callee takes a new number and keeps it for the rest of the function.
- When the body (with its own inline calls) is done, the parameters that were replaced by their arguments are freed,
  the others first and `this` last. A parameter that wasn't replaced becomes one of the caller's locals and keeps its
  number for the rest of the function.
- Then the callee's return value gets a temporary, which keeps its number (usually `this`'s, just freed), when the
  callee returns a member by value with no conversion (`return f;` for a `float f`) or has more than one `return` (an if/return getter, by value
  or by reference). There's none when the call initialises a named local (`float l = p->Get();`), or when the callee is
  a single `return` of arithmetic (`return a + b;`) or of a member by reference (`return m_vecMoveSpeed;`).
- A parameter is replaced by its argument (so it's freed) when the argument is a constant, the address of a global, or
  a variable (a local, parameter or global); an expression of locals and constants when the callee reads the parameter
  once (`Sqrt(Distance * 2.0f)`, but not `a * a`); and a member read passed as `this` when the callee reads `this` once
  (`p->m->Get()`). It's kept for a call's result (`hp()->Get()`, `KeepIt(f())`), a member read the callee reads twice
  or more (`pTargetEntity->GetPosition()` with the if/return GetPosition, a `CLinkAddress` that FindLinkPointer splits
  into region and index), a member read or a sum of them past a call in the callee (`CMaths::Sqrt(p->f)`, as sqrtf is a
  call when it's bound), and a member read into an ordinary pointer parameter (`pf(p->q)` for `pf(const E *e) { return
  e->f; }`).

So between two sites the c1 numbers move by the kept parameters, the callees' named locals and the return temporaries
of the inline calls written between them. While a callee's own inline calls are copied, its parameters that will be
freed still hold their numbers: those nested copies are one higher per parameter, and nothing after them is (a
pVehicle->GetPosition()'s GetTranslate takes the number after its `this`, and the return temporary then takes
`this`'s).

**Try:** to move one site by one number, add or remove one kept symbol between it and the previous site, with an
inline call that compiles to the same code: a getter whose result is a return temporary in place of a member read (or
the other way round), an argument that's a call or a member read in place of a local, or a callee with a named local.
Check every form with the logging compiler and the pool hooks before try-func: a getter for a member read often moves
registers too (CCarAI::UpdateCarAI, `m_pPedIntelligence` for `GetPedIntelligence()`: 98 bytes; `m_vecMoveSpeed` for
`GetMoveSpeed()`: 3380), and `m_nModelIndex` for `GetModelIndex()` moves nothing, as that getter widens an `int16`
into a `uint32`, which counts as arithmetic: no return temporary.
