# A large draft thousands of bytes off can be a handful of statements that aren't Android's

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: flow

**Symptom:** a draft of a long function with Android's text, the right calls and a frame of nearly the right size, but
most of its bytes differing, which earlier passes took for a locals count. `CPedGeometryAnalyser::
ComputeRouteRoundEntityBoundingBox` (5f3dd0, 7264 bytes): 809 lines of an aligned `try-func --diff` (align.py).

**Try:** read the original's integer code against the draft before anything else; each of these was one statement, and
together they took the 809 lines to 185 (and the frame to the original's slots):

- `cmp esi, 1` after an `int` side was worked out from a float: the arm tests the int (`iSide1 == -1 && iSide2 == 1`),
  where Android's tests the float again (`fSide2 > fTolerance`), which makes cl keep the float alive;
- `test edi, edi / jl` ahead of `test ebp, ebp / jl`, with the registers' later uses saying which is which: the `||`
  operands the other way round (`iPlane2 < 0 || iPlane1 < 0`);
- `xor eax, eax / cmp ebx, 1 / setne al / inc eax` ahead of the epilogue is `return iChosenPath == 1 ? 1 : 2;`, and the
  same four instructions into the variable are `iChosenPath = iForceDirection == 1 ? 1 : 2;` (an `if`/`else` gives a
  `cmp`, a `jne` and a `mov`);
- a second `cmp ebx, 2 / jne` after the first branch's body is `else if (iChosenPath == 2)`, not `else`;
- a length loop counted `dec esi / test esi, esi / jle` with its pointer one float lower was Android's own
  `for (k = 0; k < n - 1; k++) ... v[k + 1] - v[k]`, which the draft had turned into `k = 1; k < n` at some point: diff
  the draft against Android's text again before trusting it;
- one more copy of `fstp st(0) / mov ebx, 2 / fstp st(0) / jmp` than the draft makes, in a chain choosing between two
  flags: `else if (a && !b) x = 1; else if (!a && b) x = 2;` where Android has `else if (a || b) { if (a) x = 1; else
  x = 2; }`. With the `||` form cl merges that store with a later arm's (`merge tail n=3` in the logging compiler's
  `blocks` lines).
