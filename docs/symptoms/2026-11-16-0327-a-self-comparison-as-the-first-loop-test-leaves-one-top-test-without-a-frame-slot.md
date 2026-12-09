# A self-comparison as a loop's first test leaves one top test without moving the frame

Family: loops

**Symptom:** the original's loop has ONE test at the top, and every path back (a switch's cases, its `ja` default) jumps
to that test, where ours is rotated (a guard test before the loop and a second copy at the bottom). The body ends in a
switch, so every `while`/`for (;;)`/goto spelling is rotated (docs/symptoms/2026-11-15-0323-*), and a `for` with an
increment isn't, but it halves the body's frequency, which changes inlining. Seen in
`CReplay::PlayBackThisFrameInterpolation` (45f380, a draft).

**Why:** rotation copies only the header block (#2583). With a first test whose value global optimisation can see,
`while (a && b)` rotates `a`, and both copies of `a` are then folded away, leaving `b` as a single top test that every
back edge reaches. A dead flag (`bool bDone = false; while (!bDone && b)`) does it, but it also makes a register-held
parameter's home slot live through the whole function (the logging compiler's `frame var` line for `_pAddress$` lists
every other variable as overlapping, against `0 3` without it), so the variables that shared that slot get one of their
own and the frame grows by 4 (45f380: 31 -> 113 masked). A self-comparison of that parameter, `while (pAddress ==
pAddress && b)`, folds the same way and leaves the frame alone.

**Try:** when the original's loop head has one test and yours is rotated, put a known-true first test in the
condition, `p == p` on a pointer the loop already uses, before a dead flag. It's invented text, so a match needs a
FAKEMATCH tag. `while (x = ..., p == p && b)` isn't rotated at all (rot.py logs `7`, header_exits) and gave the same
code here.

**Also seen:** stores through `RwFrameGetMatrix(pFrame)->pos.x` written out each time fold every offset into
`[frame + k]`, where a `RwMatrix *pMatrix` local is worked out with `add eax, 10h` once the first stores are done
(45f380, 10 masked lines).

**Why the flag moves the frame and the self-comparison doesn't (cfb, 2026-11-25, #4129).** A register parameter's
home slot is live through the loop that holds its first IL reference
([11-25-1407](2026-11-25-1407-a-register-parameters-home-slot-is-live-through-the-loop-that-holds-its-first-il-reference.md)).
Once the guard copy of `!bDone` is folded, pAddress's first reference is the 8 test inside the loop, so its slot is
live round the loop (not the whole function) and can't be shared. A folded test that reads through pAddress leaves a
reference in the guard, and so does any read of pAddress before the loop: a used `bool bFinished` flag with
`uint8 *pPacket = &pAddress->field_4[pAddress->field_0];` before the loop gets the original's frame (`4ch`). That form
is still off for another reason: turning case 0's `return true` into the flag's `break` leaves the loop two exits
instead of three, which cools case 17's Extract site out of line (1031 bytes,
[11-25-1407](2026-11-25-1407-a-loops-exit-flow-is-split-evenly-over-its-exits-so-a-return-in-the-body-makes-it-hotter-than-a-flag-and-break.md)).
cfb also found that a `for` whose increment only recomputes the test's value (`for (pk = ...; *pk != 8; pk = ...)`)
is rotated like the `while`, as the increment merges into the latch; so is a comma head or `while (*(pk = ...) != 8)`.
