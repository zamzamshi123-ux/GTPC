# A comparison flip kept for its count was wrong: read both arms' entry tests in the original first

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: loops

**Symptom:** a generated variant (`if (a < b)` over an ascending and a descending loop written `if (b > a)`) lowers
the differing-instruction count together with two others and is kept as "agreeing with the original's entry tests".
`CWorld::ProcessLineOfSight` (56ba00), the row's `if`: 2026-11-13-1428-every-comparison-turned-round-* kept `nEndX >
nStartX` there with both last columns' `LastYTile > CurrentYTile` (382 to 140).

**Try:** read the original at that `if` before keeping it. The row's is `cmp ebp, [esp+74h]; mov [esp+78h], ebp; mov
eax, ecx; jge` and both arms go straight into their loop with no test, which is `nStartX < nEndX` (after `a < b` both
loops lose their entry test, 2026-11-13-0437). Written back that way, with the other two flips kept, the count is 101
and 14 with slots and padding masked, all of it padding; the descending loop's `mov ebp, [esp+78h]` reload and both
argument-load orders the earlier note listed as left over went with it. So the count fell for `nEndX > nStartX` only
because the diff re-aligned, as that sweep's other symptom file says of the vector and literal variants; it holds for
comparisons too. What to check per `if`: the compare's operand order and its jump (`cmp a, b; jge` is `a < b`; a load
of `b` into a register ahead of `cmp a, reg` here came with `b > a`), and which arms have a test. After a set of flips
is in, turn each one back alone: the one that isn't a form improves the count when undone. In this function all six
`if`s over the diagonal's columns are `Next/LastYTile > CurrentYTile` and each one written the other way leaves over a
hundred instructions different, so those six are decided by the bytes; `GetIsLineOfSightClear`'s last columns are
`CurrentYTile < LastYTile`, so the sibling isn't a guide to which.
