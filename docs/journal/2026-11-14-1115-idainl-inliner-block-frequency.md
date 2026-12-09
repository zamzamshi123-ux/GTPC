# 2026-11-14: cl 13's inliner block frequency, read from C2.DLL (idainl)

**Done:** read the inliner's scoring (10771671) and the static block-frequency estimate it uses (10770099 and its
callers) in a copy of cl 13's C2.DLL, and checked them with a hook that logs every block's frequency. Matched
`CRunningScript::ProcessCommands1100To1199` (48a320) with its pickup loop as a `while` (FAKEMATCH #2448). Reworded
#2181's tag in `CPedPath::CalcPedRoute` with the reason.

**Learned:** the frequency rule, and why a `for` leaks: C2 takes every `for` with an increment for an irreducible loop,
which gets no exit flow (symptom 2026-11-14-1115). The weight divides by 7, not 3, in blocks colder than the top, and is
computed from the cost before a static's discount; `early` is the cost less fixed bonuses of 5, 2, 3 and 10 (symptom
2026-11-14-1116), so `operator-` with a call's result can be 11, 14 or 16 but never 13.

**Decided:** #2181 stays a FAKEMATCH: with the line table's three `for`s the eight calls need about four more tests
ahead of them. For 48a320 the line table's `for` can't inline `operator-` either, so the `while` is a tagged match.

**Next:** why the original's verdicts follow non-leaking loops in #2181, #1803 and 48a320 while `AdvanceCurrentScanCode`
in the same function needs the node loop's leak. The block-frequency hook is in `/home/owner/.cache/gtasa-pc/ida/inl/hook/`.
