# A `(a ^ b) && call()` early return was an if nested in an if

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** a run of `if ((a[i] ^ a[j]) && f(...)) return false;` tests over a small bool array has the original's
instructions but other registers: cl loads one element into `al` ahead of the previous test and reloads it after each
call, where the original loads each element into `bl` right after the call before its test, and the rest of the
function (an EH state store after a call, far above) can also come out one node off. Seen in
`COccluder::ProcessOneOccluder` (71e5d0, 13 masked instructions).

**Try:** `if (a[i] ^ a[j]) if (f(...)) return false;` (braces or not), or the test as a ternary,
`if ((a[i] ^ a[j]) ? f(...) : false)`; both gave the original's code where the `&&` form doesn't. libGTASA can't tell
them apart (its rows are one line per test either way). In 71e5d0 that also let a bracket round a lone call
(`SetRotateX((GetRotX()))`), kept for the region's cut, go: the function then matched.
