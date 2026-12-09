# An inlined callee's loops and tests don't count toward its caller's block frequencies

Family: calls

**Symptom:** a call's inline weight changes when a piece of logic ahead of it, or in the test it sits under, is moved
into an inline helper or written out in place, with the code the same either way; or a `bool` local, `== true` or a
ternary in a test moves a verdict.

**Why** (crE, scratch callees, the logging compiler's `site freq=`): C2 estimates the caller's block frequencies from
the caller's own text, before anything is expanded into it:

- `Loop(n); callee(5);` with `Loop` an inline `for (i = 0; i < n; i++)` is at 1.0; the same `for` written in the
  caller leaks: 5.0. `Ifs(n); callee(5);` with two nested ifs in the inline: 1.0.
- `if (Both(a, e))`, `Both` an inline `return a && !e->IsPed();`: 0.5; `if (a && !e->IsPed())`: 0.25.
- A call inside an inlined copy is weighed at the copy's own block frequency times its expansion site's: an inline
  with the call under two ifs (0.25 on its own) expanded in a `for` body (5.0) gives 1.25.
- Which two-term tests count as one level: a materialised value's branches rejoin before the test, so
  `bool d = a && b; if (d)`, `if ((a && b) == true)`, `if (a & b)`, `if (a ? b : false)` and an inline returning
  `a && b` are 0.5; `if (a && b)`, `if (a) if (b)`, `if (!(!a || b))`, `if (a != false && b)` and a compare in the
  second term are 0.25.
- A `volatile` local or read in the caller moves no frequency and no weight (weighted 64 with and without); in a
  callee, a volatile local costs the loads and stores it keeps (+24 for seven reads of `volatile int t = a`) and a
  volatile read of a location read anyway costs nothing. It never refuses inlining (cl 13 or VC6, where the cast is +1
  node). So `volatile` acts on the allocator and scheduler, not on the inliner.

`CStencilShadows__ListEntities` (711760, #1525): its object walk ahead of the vehicle loop was
`for (...; pObject; pObject = pNext)`, an increment `for` whose leak put the vehicle loop's `FindStencilShadowObject`
call at 0.195 (weighted 61, inlined; only `#pragma auto_inline(off)` kept it a call). As
`while (pObject) { pNext = ...; ...; pObject = pNext; }`, the original's form for a walk that saves the next node
(libGTASA's `RpAnimBlendClumpRemoveAssociations`, `while (pList)` at 510:2), the call is at 0.039 (weighted 176) and
stays a call, with no pragma and no helper.

**Try:** where the DWARF shows a helper inlined at a line, putting the helper back is a backed lever on every later
call's weight; where it doesn't, an invented helper is a weight lever and needs its tag. Look at the loops ahead of a
call that inlines where the original calls: a `for` with an increment written in the function leaks, the same loop in
an inlined callee doesn't, and a list walk that saves its next node is a `while` in the original's style.
