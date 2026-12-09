# A no-code probe that holds exactly one locals-class number, to measure each site's shift

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: tools

**Symptom:** a draft whose last differences are operand-order swaps decided by C2 numbers mod 4 (#2499, #2513,
#2532), and you need to know how many locals-class (c1) numbers each site wants held ahead of it, without changing any
code. Unused locals don't do it: a named local is numbered at the function's start and moves every site at once.

**Try:** `template <class T> inline T KeepIt(T x) { return x; }` above the function, and `KeepIt(...)` round a
pointer or bool CALL RESULT or a MEMBER LOAD at the spot to probe (`if (KeepIt(pVehicle->UsesSiren()))`): the
inlined parameter is kept (#2532's rule) and compiles to nothing. Each probe at a separate spot adds one (nested
`KeepIt(KeepIt(x))` adds only one; four are the same as none, mod 4); a FLOAT result through it keeps nothing. Probing
41da30 `CCarAI::UpdateCarAI` showed that its three Sqrt-pairing sites each want their own shift (APPROACHPLAYER_CLOSE
+1, DO_DRIVEBY_CLOSE 0, ESCORT +1 counted from the start of the mission switch's KILLPED cases): with probes at
APPROACHPLAYER_FARAWAY (1), APPROACHPLAYER_CLOSE's body/DO_DRIVEBY (3) and ESCORT's 240 test (1) the whole function
matches, so the original's held symbols differ at three places, not one. It's a measuring tool, not a fix: a draft
kept with it would be a FAKEMATCH.
