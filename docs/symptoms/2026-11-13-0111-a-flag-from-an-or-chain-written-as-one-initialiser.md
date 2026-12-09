# A flag set from an || chain: one initialiser stores its false after the compares

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: order

**Symptom:** a bool local set from a chain of equality tests (`bShotgun`, five weapon types) where the original's
`mov byte ptr [esp+N], 0` sits just before the last compare's `jne`, and every earlier compare jumps to the
`mov byte ptr [esp+N], 1`; ours stores the 0 before the first compare. Seen in `CEventDamage::ComputeDamageAnim`
(4b3fc0), whose Android text is `bool bShotgun = false; if (a == X || a == Y || ...) bShotgun = true;`.

**Try:** the flag as one initialiser, `bool bShotgun = a == X || a == Y || ...;`. An `if (...) b = true; else b = false;`
or a `(...) ? true : false` initialiser give the same code; only the `= false` initialiser followed by an `if` puts the
zero first.
