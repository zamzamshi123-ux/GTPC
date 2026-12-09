# A zero in the then-arm of a null test on a variable is stored from the variable's register

Family: locals

**Symptom:** a constant 0 store on a pointer's null path comes out as `mov [m], eax`, where eax holds the pointer,
known to be 0 there. The original has `mov dword ptr [m], 0`, which is 4 bytes longer, so everything after it moves.
A float 0.0f is replaced the same way, by its bits: in CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) it's the z of
an inlined `CPlaceable::GetRight()`, threaded into the null arm of a pointer select ahead of it.

**What it is** (measured on small cases with cl 13 at the game's flags, `tools/logging-cl.py`): it's decided before
register allocation, not by a peephole. The scheduler's log (`sched node ... mov DWORD PTR $T[...], eax`) already has
the register. All three of these have to hold:
- the zero is in the then-arm of an equality test with 0: `if (!x)`, `if (x == 0)`, or an `if (x) {} else ...` whose
  then-arm is empty or folds to nothing (`pp = pp;`, `pp += 0;`, a dead store), as the front end turns that into `!x`;
- x is a variable at the test: a named local read more than once (`M *pm = p->m; pp = &pm->t; if (!pm) ...`), or a load
  that an earlier use in the same path has already turned into a temporary (`pp = &p->m->t; if (!p->m) ...`);
- nothing between the use and the test makes cl read x again (a store to an `int` global does, so it reloads).

None of these gave the register; each stored the immediate:
- `if (x) A; else { ...0... }` with a non-empty A;
- the ternary `x ? a : b`;
- an inline getter `if (m) return a; return b;`, as `CPlaceable::GetPosition()` is written;
- a named local read once (`M *m = p->m; if (m) ...; else g = 0;`), as it's folded into the test;
- `g2 = (int)p->m; if (!p->m) g = 0;`.

None of these took the register away: `!x` spelt `== 0`, `(int)`, `< 1`, `!= 0` inverted, through an inline
`HasFull()` or a `bool`/`int` flag set from the test, a cast of the member's address to `int *`, `unsigned *` or
`void **`, or an unused label, `if (false-local)`, `do {} while (0)` or empty loop between the address and the test.
Nor, on 6513a0 (hd25), any control-flow spelling of the null arm after the address: `if (m) goto L; p = ...; L:`, `if
(!m) goto N; goto D; N: p = ...; D:`, `do { if (m) break; p = ...; } while (0)`, `switch (m != NULL) { case false: p =
...; }`, `if (m) ; else p = ...`, `p = m ? p : &...`, or a then-arm that ends in a goto to the next line.

**For a pointer select** (`pp = &m->t; if (!m) pp = &tr;` and every other spelling with no definition of the pointer
in the non-null arm), the zero register and the pointer's colouring priority are the same fact: the pointer's
definition sits in the test block, so its prio is the higher one (13 against 9 in the small case, hd16's lever on
6513a0), and the null arm is the then-arm. In 24 small forms the prio-13 ones all stored eax and the prio-9 ones all
stored the immediate. A non-null arm with real code (`if (m) rz = p->GetRight().z; else { pp = &tr; rz = ...; }`) gave
both prio 13 and the immediate, but code of its own.

**Try:** if the original stores the immediate on a null path, its select was an if/else with the non-null arm first
or an inline getter's `if (m) return ...;`, not `if (!m)` after the non-null address. Look for the priority it needs
somewhere else.
