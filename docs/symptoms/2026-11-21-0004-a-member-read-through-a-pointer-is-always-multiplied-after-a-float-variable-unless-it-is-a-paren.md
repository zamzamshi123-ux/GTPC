# A member read through a pointer is always multiplied after a float variable, unless it's a paren

Family: floats

**Symptom:** the original loads a member through a pointer first and multiplies a float local into it (`fld [ecx+4]`,
`fmul [esp+..]`), as in CTaskSimpleFight::FightHitCar (61d0b0, #2055: libGTASA's columns give
`.00075f * pHitCar->pHandling->fMass * fStrikeDamage`), and cl 13 loads the local first whatever order the source has.

**Why** (crL, logging cl 13, toy `~/.cache/gtasa-pc/research/crL/t/ml.cpp`, `ml2.cpp`, and FightHitCar itself): after
the commute sort, the x87 lowering logs `commute ... mul lower [(op1 [p+900] p)+4] _fStrikeDamage$$9 -> _fStrikeDamage$$9
[...]`: a product of a bare memory operand through a pointer and a float variable is turned round to put the variable
first, by kind and not by number. It happens for a local, a `const` local, an address-taken local (passed by pointer before
or after), a parameter, a global, a `float &` to a local, `p->q[0].m`, `(*p->q).m`, a member through a local copy of the
pointer, `(float)` on either side, the constant written first or last, and either arm of an if/else. No `lower` line is
made, and the member stays first, only when the member's operand is a sub-tree: `(p->q->m)` (the tag's bracket),
an inline getter returning the member **by value** (`inline float Mass(C *c) { return c->pHandling->fMass; }`), or a
named float holding it (`float m = p->q->m;`). A getter returning `const float &` is swapped like the bare read. A
`double` local, or a `double` constant (`.01 *`), gives other code altogether.

**Try:** if the original's text is the bare member (the columns show it), no spelling of the product gives the
original's order in cl 13; its operand was a sub-tree there. Look for a backed getter or local (libGTASA's inlined
records, the DWARF's locals) before keeping a bracket, and tag the bracket if there's none: in FightHitCar the
columns rule out both, and the by-value getter and a named local also move the load above the argument pushes in
the real function (138 bytes, #2055).
