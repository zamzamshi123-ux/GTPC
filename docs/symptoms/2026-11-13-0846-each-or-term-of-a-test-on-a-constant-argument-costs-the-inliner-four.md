# Each `||` term of a test on a constant argument costs the inliner 4, and an if chain doesn't

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original inlines a function at a site that passes a constant, where cl calls it, and the logging
compiler's `early` is a few over `inlT=74` at the function's top level, where `weighted` is `early` and no loop or
`if` can move it. `CPad::ResetAverageWeapon` (541290) is the bytes of `GetWeapon(NULL)` inlined, and the call scored
`cost78=204 early=79 weighted=79`.

**Try:** `early` is the callee's cost with the constant argument folded in, and how the callee's test on that
argument is written moves it without changing the callee's own code. Measured on `CPad::GetWeapon` (540180), whose
shoulder test is `pPed && (a || b || c)` setting a bool:

| the test | early | GetWeapon's own bytes |
|---|---|---|
| `if (pPed && (a \|\| b \|\| c)) flag = true;`, or the same under a separate `if (pPed)` | 79 | the original's |
| `if (pPed) { if (a \|\| b) flag = true; else if (c) flag = true; }` (either pair joined) | 75 | the original's |
| `if (pPed) { if (a) flag = true; else if (b) flag = true; else if (c) flag = true; }`, or `pPed &&` in each | 71 | the original's |
| `bool flag = pPed && (a \|\| b \|\| c);`, a ternary, or an if and else | 75 | others |
| a later `if (flag && other) flag = false;` for `if (other) flag = false;` | 68 | others (the NULL path is threaded past it) |
| `pPed->m_pPedIntelligence` for `pPed->GetPedIntelligence()` (three times) | 81 | the original's |
| the pad's inline getters for its members, `!= NULL`, a getter one level deeper | 79 | the original's |

With the chain the call inlines (71) and both functions match; it's a FAKEMATCH (#2194), as nothing says which form
the original had and `WeaponJustDown` keeps the single test. So when a top-level call with a constant argument is a
few over the limit, split the `||`s of the callee's tests on that argument into `else if`s one at a time: each is 4,
and the callee's out-of-line copy doesn't change.
