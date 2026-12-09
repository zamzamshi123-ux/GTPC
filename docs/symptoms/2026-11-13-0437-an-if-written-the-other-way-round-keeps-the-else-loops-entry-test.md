# An `if` written the other way round keeps the else loop's entry test, and with it the registers

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: loops

**Symptom:** `if (a < b) { for (i = a; i <= b; i++) ... } else { for (i = a; i >= b; i--) ... }`, and the original has
`cmp a, b; jge else` and then, at the `else`, the same compare again with a `jl` over the descending loop (`cmp ebp, eax;
mov ebx, ebp; mov [esp+10h], ebx; jl`), which can never be taken. Ours goes straight into both loops, and from there
on the two loop variables of the nest have each other's register and stack slot, and every local before the nest sits
one slot (4 bytes) lower. `CWorld::GetIsLineOfSightClear` (56a490), the column loop of its diagonal walk: 2167 bytes
differed.

**Try:** write the `if` as `b > a`. cl drops a loop's entry test when the `if` above it says the same thing with the
operands in the same order: after `a < b`, both `a <= b` and (in the `else`) `a >= b` go; after `b > a` only the
ascending loop's does, and the descending loop keeps its `cmp a, b; jl`. With the test kept the function is 9 bytes
off, all of them one x87 scheduling difference elsewhere. The same function shows both spellings in the original: its
first column's `if` is `NextYTile > CurrentYTile` (test kept), its last column's `CurrentYTile < LastYTile` (no test),
and Android's text has `CurrentYTile < NextYTile` in the loop, where its compiler gives the same code for either.
`!(b <= a)` compiles as `b > a`. A loop that runs on the `if`'s own variable (`for (; a <= b; a++)`) keeps both entry
tests (`cmp b, a; jle else; cmp a, b; jg`), which is what `CWorld::ProcessLineOfSight` (56ba00) has in the original,
though that form alone doesn't match it. So when a loop under an `if` has an entry test that looks redundant, or lacks
one, count which arms have it before looking at registers: none, the else arm only, or both, each is another spelling.
