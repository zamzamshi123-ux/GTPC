# cl 13's block frequency for the inliner, and why a `for` leaks

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a call's inline `weighted` moves with the loops and tests ahead of it, a `for` with an increment makes
everything after it look hotter than a `while` does, and the tables of measured frequencies (11-13-0801) don't say why
or let you work out a new shape.

**Try:** compute the frequency. Read from C2.DLL (`freq_propagate` 10770099 and its callers in `ida/inl/C2.DLL.i64`)
and checked against the logging compiler with a hook that prints every block's frequency (below):
- The function's first block has 1 (C2 keeps 1e8). Blocks are taken in layout order. A block's outflow is the sum of its
  incoming edges, and whatever of it isn't already on an out edge is split equally between the out edges still without
  a value: each two-way test halves, and a `switch` gives each of its targets 1/N after its range test has halved
  (N distinct targets, `default` included: 59 in `ProcessCommands1100To1199`, each case 0.0085).
- A loop header's outflow is 10 times the flow that enters it from outside (its back edges have no value yet).
- When C2 reaches the header of an ordinary loop, it first gives the loop's exit edges the flow that entered it, split
  equally between them. So the code after a `while` or `do` gets back exactly what went in, and the body gets the rest
  of the ten: a `while` body 9, a `do` body 10, a `while` with two tests in its condition 9 (each exit 0.5), one with an
  `if (b) return;` in it 9 before the `if` and 0.5 after the loop.
- A loop C2 marks irreducible gets no such exit flow: its exits take an equal share at their test like any branch. A
  `for` with an increment is always one: the front end lays it out as the increment first, then the test the init
  jumps to, then the body, so the loop's first block doesn't dominate its latch (`loop_find` 107402F9 sets flag 1 at the
  loop's +48h). The flag is copied to every loop round it. So after a `for`, the code gets half the header's tenfold, 5
  times what went in, inside its body too (the body 5); a `break` in it adds its own share (after a `for` with a break,
  7.5); a second `for` after the first starts from 5 (body 25); a `while` round a `for` is irreducible too, so after it
  5 and the inner body 25.
- A block reached only from blocks still without a value after three passes in layout order, and every edge still
  without one, defaults to 1. A test on a constant (`if (1)`) is still a test at this point (0.5), a `do ... while (0)` is
  a loop (10), and `for (;;) { ...; break; }` isn't one.

Checked on scratch callees (predicted / logged frequency, from the weight): `if` 0.5 / 0.5, two `if`s 0.25 / 0.25, `while`
body 9 / 9.3, `do` body 10 / 10.4, `for` body and after 5 / 5, `for` with a break 5 and 7.5 / 5 and 7.3, two `for`s 25 /
28, `while (a && b)` 9 and 1 / 9.3 and 1, `while` with a return 9 and 0.5 / 9.3 and 0.5, `for` with a return 2.5 and 5 /
2.5 and 5, `while` round a `for` 25 and 5 / 28 and 5, a `switch` of four targets 0.125 / 0.125 (the logged weights only
give hot frequencies to about 10%).

In `CPedPath::CalcPedRoute` (453690) the hook gives the eight `PossiblyAddThisNode` blocks 44 with Android's text and
1.46 / 0.73 with our FAKEMATCH `while`s and `!Done`; early 83 needs 1.48 or less. Android's line table has all three
`for`s (`++` at 98:45 and 100:46, the aDistList test's `<` at 163:18), and each one multiplies what follows by 5: with
the sector loops as `for`s alone the calls are at 4.4 (weighted 61), so a source with them needs about four more tests
ahead of every call. Under this estimator no form of the search that keeps the line table's statements does it. In
`ProcessCommands1100To1199` (48a320) the original's pickup `for` (`++` at 4734:80) puts `operator-` at 1.25 x 0.0085 =
0.0106 (weighted 200), where it needs more than 0.0323. The `while` gives 4.5 x 0.0085 (64) and the function matches
(FAKEMATCH #2448). So the original's verdict is the one cl 13 gives for a `while` in #2181, #1803's four functions and
48a320, while in `CalcPedRoute` itself `AdvanceCurrentScanCode` needs the node loop to leak (38; 78 with no `for` leaking
at all). Why the original compile treats those `for`s differently is still open.

The hook: `/home/owner/.cache/gtasa-pc/ida/inl/hook/` (`patch.py` adds it to a worktree's `build/logging-cl/BIN/C2.DLL`
on top of the logging copy; each function then logs `freq <name>` and a `blk` line per block with its frequency as
`high.low` dwords of the 1e8-based value, its loop's first and last block and flag, and its out and in edges).
