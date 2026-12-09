# cl 13 lowers a small switch as a chain of subtractions only when a case is 1 or 2 past the one before it

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a switch with few cases compiles to `dec al; je` or `sub eax, N; je` in one function and to `cmp`/`test`
with a `je`, or to a branchless `sete`/`lea`, in another. A one-case switch on a bool gives `dec al; je` for `case
true`, while a lone `case false` comes out like an `if` and is if-converted.

**Try:** compute it. The back end (C2) lowers the switch, not the front end, which only promotes the bool to int. C2
narrows that back to the byte when every case value fits it. It drops the cases that go where the default goes, merges
neighbouring values with the same target into ranges, and with fewer than 4 ranges under /O2 it writes a compare chain
(4 or more give a jump table). It takes the chain of subtractions (`sub` by the gap to the previous case, `dec` for a
gap of 1) only under /Og (on in /O2), only on an operand of 4 bytes or less, and only when every case is a single
value, the values go upward from 0 and none is negative. On top of that, counting from 0, at least one gap must be 1 or
2, or a value must fall outside a signed char while its gap fits in one. Otherwise each case is a plain `cmp x, v; je`
(`test` for 0). A subtraction chain is a node of its own that's only expanded after the if-converter has run, so it's
never if-converted. The plain compares are ordinary compare-and-branch pairs, and the if-converter can turn them into
`sete`/`lea`. Examples on a bool: `case true` alone gives `dec al` and the branch stays; `case false` alone gives
`test al, al` and is if-converted when both arms are constant returns. `case false` with `case true` gives `sub al, 0;
je; dec al; je` (the 0 is kept as a subtraction because the chain needs it), and a `default: __assume(0)` leaves out
the last compare. On ints, one case at 3, 200, -1 or 0 is if-converted, cases at 1 or 2 give `dec`/`sub 2` and keep
their branches, 3 and 4 give `sub 3; dec`, and 1000 and 1100 give `sub 1000; sub 100`. So no switch on a plain bool
gives `test al, al; jne` with both branches kept: any `case true` makes a subtraction chain, and without one the
compare is plain and if-converted. In C2.DLL, 1078a7d6 makes this choice, 1078a72f writes the chain and 1078a0e9
chooses chain, table or split (`Switch_*` in `ida/sw/C2.DLL.i64`). See also
[the two if-conversion stages](2026-11-14-1104-two-stages-if-convert-a-constant-select-and-the-original-escaped-both.md).
