# A later use makes a null-tested parameter a variable for the zero register

Family: locals

**Symptom:** a constant 0 stored in the then-arm of `if (!m)` comes out as an immediate in one function and as m's
register in another that differs only by a use of m after the `if`. It looks like liveness decides it, but it doesn't.

**What it is** (cl 13 at the game's flags, small cases; scratch in hd49's toy folder): it's the second condition of
2026-11-18-0203 (x a variable at the test, not a load folded into it).
- `if (!m) { o->x = h; o->y = h; o->z = 0; } else *o = m->right;` with m a parameter stores `mov dword ptr [eax + 8],
  0`. Add `use(m);` or `call(); use(m);` after the `if`, and it's `mov [eax + 8], esi` (m's register). A read of m
  in the else arm doesn't do it.
- With m read before the test (`V *p = &pp->m->pos; if (!pp->m) { p = &pp->t; r.z = 0; }`), it's m's register even
  with m dead after the join (`mov dword ptr _r$[esp + 24], eax`). So a later use only counts by making m more than a
  one-read load.
- With two zero fields (`o->y = 0; o->z = 0;`) neither form shows it: cl makes one zero register (`xor ecx, ecx`, `cmp
  eax, ecx`) and stores both from it.

**Try:** to get the immediate in a then-arm of `if (!m)`, m must be read once, at the test. A use of m before the test
(an address taken from it, an inline getter that tests it) or after the join both give the register. Lengthening m's
range makes the register more likely, not less.
