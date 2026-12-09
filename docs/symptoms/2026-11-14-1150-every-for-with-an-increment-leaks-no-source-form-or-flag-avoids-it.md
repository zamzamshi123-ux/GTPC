# Every `for` with an increment leaks; no source form or flag avoids it

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a call after (or inside) a `for (init; cond; inc)` gets the inline weight of a hot block, as symptom
2026-11-14-1115 explains (C2 takes the loop for an irreducible one, so its exits get half the header's tenfold flow).
The original's verdicts in `CPedPath::CalcPedRoute` (453690, #2181), `ProcessCommands1100To1199` (48a320, #2448) and
#1803's functions look like a `while`'s, though Android's line table has `for`s there, while `CalcPedRoute`'s
`AdvanceCurrentScanCode` looks like it needs the node loop's leak. So it looked as if some `for`s leak and some don't.

**Try:** nothing in the loop's text. Read from the compiler (`ida/forleak/C1XX.DLL.i64` and `C2.DLL.i64`):
- cl 13's front end writes IL as it parses, in one pass. Its grammar action for a `for` header (reduction 442 in
  `yacc_reduce_actions` 1045111A) calls `for_emit_header_inc_first` (1044D452). That pushes the test, continue and
  break labels and, when the increment expression is there, writes `goto TEST; CONTINUE: <increment>; TEST:` and then
  the condition held over from the previous reduction. Without an increment the test label is the continue label and
  nothing is written ahead of the test. There is no other path: no option, pragma, loop shape, constant bound or
  first-test-known-true case is looked at. A `while` (443/444, 1044D7DE) writes its test label and condition first.
  The front end's statement tree (dword 10576324, the one that rearranges a `for` into test, body, increment at
  1044CF80) is a separate record for its own flow checks and never reaches the IL.
- C2's inliner runs before any other optimisation, on blocks in IL order. `loop_find` (107402F9) walks the blocks in
  layout order. For each one it looks for a predecessor further down whose path back stays in that index range, where
  the block doesn't dominate that predecessor. A `for`'s increment block is first in layout, but the test is entered
  from the init, so the increment never dominates the body's last block. The loop is always irreducible (flag 1),
  and the flag is copied to every loop around it. The dominators are exact (iterated to a fixed point), and the block
  count doesn't matter (checked with 400 tests ahead of the loop).

The front end's layout, logged with the block-frequency hook (`ida/inl/hook/`), against the rule:
- `for` with `i++`, `++i`, `i += 1`, `(void)i++`, `i = q(i)`, a comma increment, a pointer step, a declaration in the
  init, a constant bound (`i < 40`), `continue`, a `break` or `return` in the body, a nested `for`, an `if` around it, a
  `switch` case, a `try` block, a destructor in scope, a label ahead of it, `do { } while (0)` around it, a 400-block
  function, `register`, `__assume`, `#pragma inline_depth(0)`: all flagged, code after them at 5 (body 5, two nested
  25) as predicted.
- `while`, `do`, `for (i = n; i--; )` and `for (;;)`: not flagged; code after them at 1 as predicted.
- `#pragma optimize("g", off)` turns the estimate off for the function altogether (no weights), not just the loop.

**So:** under cl 13.00.9466 a `for` with an increment always leaks, whatever its form or place. Where the original's
verdict is a non-leaking loop's, the original's text at that loop wasn't a `for` with an increment, or something else
in the function makes up the difference. In 48a320 (`operator-` needs a frequency above 0.0323 and the `for` gives
1.25 x 0.0085) and #2181 (the eight calls need 1.48 or less and the line table's `for`s give 44) no `for` with the
line table's increment can give the original's code, so those FAKEMATCHes stay. `CalcPedRoute`'s node loop is weak
evidence for a leak: with no loop leaking, `AdvanceCurrentScanCode` (early 33) sits at 0.094 and needs only more than
0.103 (weighted 78 against 74). So 10% more flow ahead of it would do instead, and every verdict in the function fits
loops that don't leak at all.
