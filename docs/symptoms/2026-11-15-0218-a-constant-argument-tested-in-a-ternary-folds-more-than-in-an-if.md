# A constant argument tested in a ternary takes more off the inline cost than in an `if`

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** one inline callee is expanded at a site that passes a constant (and the log's `early` there is far below
its `early` at other sites), or the original expands it at a constant-argument site where cl calls it. The gap
between two sites' `early` is more than their arguments' 5/2 bonuses: in `CPedAcquaintanceScanner::AddAcquaintanceEvent`
(606ba0) `CEventAcquaintancePedHateBadlyLit`'s constructor (cost 108) is `early=50` with `(pPed, -1, CVector(0, 0, 0))`,
and 99 in its `CloneEditable` (5ff2e0) with members.

**Try:** count C2's constant-argument bonus (`inl_arg_bonus` 10771831 calling 107746dd; the callee's tests are recorded
by 1071b759 from 1072edf0). For each test of a parameter against a constant in the callee, a constant argument
subtracts cost * (the share of the callee's tuples the test removes) / 65534 from `c`. The arm shares are taken
separately only when the test reads the parameter itself; otherwise both take the smaller arm. Measured on that
constructor: every `if` form gives 40 to 50 (Android's assign-then-`if (m_iTimeSpotted == -1)`, the test on the
parameter, if/else either way round, two ifs, an empty else), and two ternaries
(`m_x = p == -1 ? f() : p;` for each member) give 66, early 8. So a callee inlined only where a constant is passed,
by more than the `if` bonus explains, may have tested it in ternaries; check the out-of-line copy, as the ternaries
also change that (here 5ff250 went 0x70 -> 0x5c, so they were not the original's). The bonus also has a caller-level
term: when bit 0x40000000 of the caller's record (+84h) is set, `c` drops by cost * the callee's share of stores
through a pointer parameter; what sets it is not yet read.
