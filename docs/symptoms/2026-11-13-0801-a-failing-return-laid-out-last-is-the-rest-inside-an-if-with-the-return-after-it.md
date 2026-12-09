# A failing return laid out after the function's last `return true` is the success path inside an `if`

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original has one `return false` block as the very last block of the function, after the
`return true` epilogue, and an early test and a loop's give-up test both jump forward to it. Ours keeps the early
test's copy in place (seven instructions after the test) with the loop's test jumping back to it, which also moves
the alignment padding of the loops after it. `goto fail;` from both with `fail: return false;` at the end puts the
block after the loop instead. `CPedPath::CalcPedRoute` (453690).

**Try:** leave the search loop with `break` on both outcomes and put what follows a success inside `if (Done) { ...;
return true; }`, with `return false;` as the function's last statement:
`if (Done || CurrentDist == 414) break; CurrentDist++; } if (Done) { walk back; return true; } return false;`. cl
threads the flag away (no test of `Done` is left), and the early `if (...) return false;` merges into that last copy.
With Android's `if (CurrentDist == 414) return false;` inside the loop, nesting the rest of the function under the
early test's opposite or a `break` followed by `if (!Done) return false;` kept the first copy.
