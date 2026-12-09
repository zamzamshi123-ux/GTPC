# A loop whose first test is known keeps its second test as one test at the top

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** the original's loop has ONE test at its top and the latch jumps back to it; ours has a guard test before
the loop and a copy of the test at the bottom (cl rotated it). An arm before the loop that makes the test false (`total
= size` ahead of `while (total < size)`) is then threaded through our guard straight to the return and laid out after
the loop, where the original runs it through the loop's test. Seen in `CAEWMADecoder::FillBuffer` (5027d0).

**Why:** cl rotates a loop (C2 `loop_rotate` 10784177, in the first loop pass, before global optimisation) by copying
its HEADER block's test to the latch and keeping the header as a guard. With `while (SUCCEEDED(hr) && total < size)`
and `hr = S_OK` before it, the header is the `hr` test alone: that is what gets copied. Global optimisation then
knows `hr` at the guard (S_OK) and at every jump into the bottom copy (each comes from a SUCCEEDED or FAILED branch on
the same `hr`), so it threads both copies away. What's left of the condition is `total < size`, which was never the
header: it stays a single test inside the loop, and as every back edge goes to it, the arm's edge isn't threaded past
it. A plain `while (total < size)` makes that test the header, so it's rotated and the guard is threaded.

Checked with a logging copy of C2 that reports `loop_rotate`'s exit and the header's and latch's tuples: all of these
are still rotated, and each gives the same bytes as the plain `while`: `for (;;)` with the test and a `break` inside,
`while (true)` / `do ... while (true)` with an `if (... ) break;` first, `if (total < size) {...} else break;`, a goto
loop, `while (size > total)`, `!(total >= size)`, `?:` or a comma in the condition, a bool flag, a call in the
condition (direct or virtual), an `&&` with the call second, a test after a statement, a one-block body, and a
condition with an intrinsic (`strlen`, `memcmp`, `abs`). With rotation switched off in the logging C2, the plain
`while` gives the original's code exactly, so the test's place is all that differs.

**When cl doesn't rotate at all** (each one checked on a small case): a `do ... while (cond)` (the latch ends in a
conditional jump); `while (a || b)` (the header's jump goes into the loop, `loop_rotate_header_exits` says no); a loop
inside a `try` block (the loop is flagged irreducible, +48h bit 0). The header veto 107847ec is an inline `__asm`
(tuple kind 22, op 670) or intrinsic number 222 (kind 19, op 668; `abs` is 15, `strlen` 167, `memcmp` 170, `_alloca`
216) in the header block. A call is kind 15 op 654 and doesn't stop it.

**Try:** when the original has one test at the top where ours has a guard and a bottom test, look for a condition
whose FIRST operand cl can see through after the loop pass: an `hr` or status variable set before the loop and
re-tested in the body, as in `HRESULT hr = S_OK; while (SUCCEEDED(hr) && total < size) { hr = Get(...); if
(SUCCEEDED(hr) && ...) { ... } }`. FillBuffer matched with that, and also with `if (FAILED(hr)) break;` or `continue;`
in the body, or as `do { if (total >= size) break; hr = ...; ... } while (SUCCEEDED(hr));`.
