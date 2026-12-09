# A loop's exit flow is split evenly over its exits, so a `return` in the body makes it hotter than a flag and a `break`

Family: calls

**Symptom:** a loop is rewritten with the same instructions in mind, a `return` inside the body turned into a flag
set before a `break` and tested after the loop, and an inline verdict somewhere in the body flips: a call the original
inlines is now kept out of line, though the site's own `if`s are unchanged.

**Try:** count the loop's exits. In cl 13's raw-IL block frequencies (the `freq block` lines,
[cl 13's inliner weights](../decompiling.md#cl-13s-inliner-weights)) a loop header runs ten times its entry, and the
one unit of flow that leaves is divided equally among the exit edges. So more exits leave more flow in the body (cfb,
2026-11-25, #4129). In CReplay::PlayBackThisFrameInterpolation (45f380, #2781), with the self-compare head the
loop has three exits (the folded test, the 8 test and case 0's `return true`): the header is 10.1, each exit 1/3, the
switch block 4.667 and case 17's Extract site 0.11667. With a used flag (case 0 sets it and breaks, and
`if (bFinished) return true;` follows the loop) it has two: the header 10.0, each exit 1/2, the switch 4.5 and the
site 0.1125. CPacketPlaneUpdate::Extract has early 35, so weighted = floor(35 * (6 + 1/f) / 7) is 72 at three exits and
74 at two, and 74 is inlT, out of line
([11-24-1445](2026-11-24-1445-cl-13s-inline-verdict-is-a-frequency-threshold-a-callee-of-early-e-stays-out-of-line-at-a-site-of-frequency-f-when-e-is-at-least-518-over-6-plus-1-over-f.md)).
That's the 1031 bytes (from +3e, 0xd5c) the flag form stays off by, with the frame put right by a pre-read
([11-25-1407](2026-11-25-1407-a-register-parameters-home-slot-is-live-through-the-loop-that-holds-its-first-il-reference.md)).

So a `return` inside a loop raises every block of the body against a flag and a `break`, and an extra exit is a lever
the original's text may have had. It doesn't reach #2672 (606ba0): its BadlyLit arm has no loop round it, and its
`do`/`while (0)` wrappers are a class-L test whose x10 body is the lever
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).
