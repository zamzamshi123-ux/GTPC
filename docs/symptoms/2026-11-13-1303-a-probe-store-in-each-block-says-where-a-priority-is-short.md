# A probe store in each block says where a priority is short, and an assignment after an `if` can be in both its arms

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** two callee-saved registers are swapped between a result local and a parameter, and with them the
parameter's load moves: the original loads it inside each branch (into `ebx` in one, pushed there, and into the
result's `edi` in the other, where the result is dead), ours once ahead of the test, both branches' loads having got
the same register and been hoisted. The allocator's log has the parameter's range in the big branch ahead of the
result (`_pPed$` 21, `_pReturnTask$` 16 in `CTaskComplexSmartFleePoint::ControlSubTask`, 65c1e0), and the result is
live through most of that branch's blocks without a reference.

**Try:** first find out which blocks would do, with a probe: a file-scope `CTask *gProbe;` and `gProbe = pReturnTask;`
in one block at a time, reading the `node` lines for the two ranges after each (a scratch script that substitutes
inside one function and prints them makes it one run). A block the range was only live through then counts for it
instead of against it: here a probe in any of five blocks of the branch took the result to 21-27 and gave the
original's picks, and one inside the direction test's own block (17) or in the other branch (18) didn't.
Then look for a statement that would put a reference there without code of its own. The one found: the assignment
after an `if` with no `else` (`if (dir != newDir) { ...; } pReturnTask = m_pSubTask;`) written at the end of the `if`'s
block and again in an `else`. The `else` arm is a block of its own (24 against 20), and cross-jumping merges the two
loads into the one the original has, reached by the test's `je`, the fall-through and a jump from elsewhere. It's a
FAKEMATCH (#2237): the `if` inverted matches too, and the probes say several other blocks would do. `return` isn't
such a statement: early returns of the same local (`if (...) return p;` three times in place of one `&&`) are joined
before the allocator runs and leave every number as it was.
