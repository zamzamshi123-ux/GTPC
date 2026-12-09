# An inlined getter used as an x87 operand is loaded ahead of the fsqrt, and a local copy of it folds back to memory

Family: floats

**Symptom:** the original divides (or multiplies) by a member in memory after a long x87 operation, `fsqrt; fdiv dword
ptr [esi+18h]`. Ours, with Android's inline getter as the operand, loads the member first and keeps it on the stack:
`fld [esi+18h]; fxch st(1); fsqrt; fdiv st(1); ...; fstp st(0)`. Seen in `CAESound::CalculateVolume` (4efa10) with
Android's `NormalisedDistance = Distance / GetRollOffFactor();`, 73 bytes off. The same happens with brackets round either
operand or round the getter's `return`, with KeepIt round either call, with `/=` after the Magnitude, and with the getter
written inside the call argument. Reading the member directly (`/ m_RollOffFactor`) matches, but then the getter's
out-of-line copy (4eef40) isn't emitted.

**Try:** assign the getter to a named local first and divide by the local (`NormalisedDistance = GetRollOffFactor();
NormalisedDistance = Distance / NormalisedDistance;`, or a new local or an initialiser). cl 13 copy-propagates the local
back to the member, so the division gets its memory operand and the scheduler can't hoist the load. The inliner's own
return value doesn't fold back that way: it stays an x87 register value, and its load is a separate node that the
scheduler issues ahead of the `fsqrt`. CalculateVolume matched this way, with 4eef40 (FAKEMATCH #2713, since Android has
the one statement).
