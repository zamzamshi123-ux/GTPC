# A count of C2 temporaries decides a wrapped sum of squares and an lea's base

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a `Magnitude()` sums its squares in another order than the original (cl x, y, z in one place and z, x, y
in a later loop of the same function), or an address `lea r, [a + b + k]` has base and index the other way round, and
no form of the statement moves it. The `commute` line shows only C2 temporaries: `CCover::Update` (6997e0), line 125:
`add (mul tv679 tv679) fd70 (mul tv687 tv687) 0370 (mul tv683 tv683) 0070`. A temporary's square hashes `3 * n * 64`,
16 bits, which wraps between tv682 and tv683, so tv679 (z) sorts first where unwrapped it would be last. For an
integer sum the sort decides the lea too: `CTaskComplexFollowNodeRoute::CalcGoToTaskType` (66ebe0), line 1461,
`add tv313 4e40 [tv305+0] 4008 #4`; a value read through a temporary pointer ranks `(n mod 4) * 4000h + 8`, so the
reloaded route only goes first (as the base, the original's `[edx + edi + 4]`) when its tv is 2 or 3 mod 4.

**Try:** work out from the hashes how many temporaries the line needs ahead of it, and probe that count with
`(x * 1.0f)` bracket pairs in an earlier statement (each is one more temporary, symptom 2026-11-13-0431): both drafts
matched with the predicted count (6997e0 with 4 or 5 pairs, not 1 or 2; 66ebe0 with 1 or 2, not 3). The probes are a
measurement, not the fix: the original had that many more temporaries ahead of the line, and the natural code that
makes them is still to be found (neither draft's Android forms add any; Android's ternary index in 66ebe0 fixes the lea
but loads GetSize before m_iProgress, a scheduler tie on block order).
