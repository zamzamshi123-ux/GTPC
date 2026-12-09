# An arm laid out after the loop can be a loop cl rotated where the original's wasn't

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** an arm before a `while` sets the loop variable so the loop test is known false (`total = size` ahead of
`while (total < size)`), and ours lays that arm out after the loop with a return of its own, where the original keeps
it before the loop and runs it through the loop test. In the original the loop has ONE test, at the top, and the latch
jumps back to it; ours has a guard test before the loop and a second test at the bottom (a rotated loop). Seen in
`CAEWMADecoder::FillBuffer` (5027d0, a draft).

**Why:** #2564's reverse postorder puts an arm that reaches the loop ahead of the loop, so the order rule isn't what
moves it. The rotation (loop pass, `loop_rotate` 10784177 in C2) runs first and leaves a guard copy of the test that
only the arms reach; global optimisation then threads the arm through the guard (`retarget known`) straight to the
return, and the arm then reaches only the exit. Without rotation the arm's edge goes into the loop header itself and
the original keeps it.

**When cl doesn't rotate** (read in C2.DLL): the loop's flag at +48h bit 0 is set; the latch's last tuple isn't a
plain unconditional jump to the header; the header doesn't end in a conditional jump whose target is at the parent
level (not inside this loop); 107847ec vetoes a header holding a tuple of kind 19 with op 222 or of kind 22 with op
670; or 1078478d says no, which it does when NO tuple of the latch block has bit 0 of +9 set AND one of: every block
between the header and the latch ends in a plain jmp, the body is the header's next block alone, or the block before
the latch ends in a conditional jump that leaves the loop.

**Try:** for a draft with this shape, find which of those the original's source meets. `while (a && SUCCEEDED(f()))`
against `if (FAILED(f())) break;`, and `if (x == y) { body }` against `if (x != y) continue;`, give the same code.

**Resolved (2026-11-15, rotate):** the original's loop is rotated too, but on an `hr` test that comes first in the
condition and is then threaded away, leaving `total < size` as one test at the top: docs/symptoms/2026-11-15-0431-*.

**Also seen (2026-11-15, misc3):** a loop whose body ends in a `switch` always gets an EMPTY latch (a label and a
jump, `27/705 18/656 26/706` in rot.py's log), with `break` or `continue` in the cases, with or without
`default: continue;`. The empty latch then needs one of the three shapes above to stop rotation, and the switch's
jump-table block between header and latch rules out "every block ends in a plain jmp". `loop_rotate_header_exits`
only asks that the header's taken edge leave the loop, and an `if` whose arm leaves the loop (`if (x) { ...; return
false; }` inside it) is turned round so its taken edge does. So `CReplay::PlayBackThisFrameInterpolation` (45f380) is
rotated in every form tried; with rotation switched off (`xor eax, eax; ret 8` at 10784177) its loop head becomes the
original's, but the function gets only 5 of 309 normalised instructions closer, so its gap lies elsewhere.
