# cl 13: what orders a commutative x87 op's operands

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: floats

**Symptom:** `fld a; fadd b` (or `fmul`) where the original has `fld b; fadd a`, a product's two memory operands the other
way round, or the two halves of a sum computed in the other order, and swapping them in the source changes nothing.

**Seen**, in scratch units compiled with the logging cl at the build's flags (`/O2 /Gy /GX /MT`), one thing varied at a
time. The units and scripts are in `/home/owner/.cache/gtasa-pc/helpers/rx87/` (README there).

1. **Two memory operands: by class first.** The one loaded with `fld` is, whatever the source order: a global or a
   function-local `static` (direct symbol) before a local on the stack, a stack local before a parameter, a parameter
   before anything reached through a pointer (`p->m`, `this->m`, a reference local), and anything before a constant,
   which is always the memory operand. Measured: global over local 39 of 39, global over pointer 73 of 73, local over
   pointer 81 of 81 in random units; parameter tests in `t44.cpp`.
2. **Same class: the operand the function referenced LAST is loaded first.** What counts is each operand's first
   reference in the function, a read (`use(w.z);`), a write (`w.z = x;`) or taking its address (`get(&a)`; call
   arguments are evaluated right to left, so `get2(&a, &b)` references `b` first). Components of a vector are separate
   operands: in `n.x * w.x + n.y * w.y + n.z * w.z` a single `use(w.z);` earlier turns only the z product round
   (`t41.cpp`). Operands first referenced in the expression itself count left to right, so then the RIGHT operand is
   loaded first (`gA + gB` gives `fld gB`, `gB + gA` gives `fld gA`). In random units this held for 61 of 61 pairs of
   globals and 74 of 75 pairs of different locals (the miss took a component's address), and nothing else moves it: 23 loads of other globals or 17 dead locals ahead of the
   expression, declaration order (only reference order), constant values, or a callee's body being compiled.
   Exceptions: parameters keep the first parameter first whatever is read earlier; two members through one pointer
   that weren't read earlier load the higher offset first; two components of a global reached through a reference local
   (`CVector &n = gv;`) and not read earlier load the lower offset first (read directly, `gv.x * gv.z`, they follow the
   rule); taking the address of one component (`&n.z`) can turn a later pair round.
3. **Two members through pointers that WERE both read earlier** follow the rule above only for some counts: the order
   cycles with the number of other pointer-based locations (another offset or base, or loading a pointer variable such
   as a parameter `q` or a global pointer) first read ahead of the pair, period 4. With `use(p->b); use(p->a);
   use(p->a + p->b);` and k loads `q->n[j]` ahead, the later-read `a` comes first at k = 0, 3, 7, 11 and `b` otherwise
   (`t46.cpp`, `t47.cpp`); loads between the two reads or after them, global loads and locals change nothing.
4. **A leaf against a computed operand:** the computed one is evaluated first, and a non-commutative op is turned round
   (`gC - gA * gB` gives `fmul; fsubr gC`). Two leaves in a `-`, `/` or a compare are never reversed: source order,
   `fld left; fsub right`. Two computed operands of a `-` or `/` are computed left first.
5. **Two computed operands of `+` or `*`** (e.g. `a*b + c*d`): with no earlier references the right one is computed first;
   otherwise this scored 417 of 445 random units: give each leaf its first-reference index plus a large bonus for a
   global, sum it over each side, and the larger side is computed first.
6. **The "valued locals" flip:** `float d = -(n.x * vv.x + ...); const CVector &pp = pPed->pos; float fDist = d + (n.x *
   pp.x + ...);` (IsApproachable's shape, `t18.cpp`) computes `d`'s side first or second by the PARITY of the number of
   locals and parameters first referenced before `pp`, while that count stays under about 16 (above it, always the
   same; the 20x20 map is `t25.cpp`). Every referenced local counts once (an initialised `int`, a `const float`, a
   class with a constructor, an address-taken local, an initialised local in a dead `{}` block, a parameter, even an
   unused one); an uninitialised unreferenced local, a function `static`, global loads, stores and calls don't. A local
   whose first reference comes after `pp`'s doesn't count, whatever its declaration. It needs `d`, `pp` and `fDist` all
   named: written inline, without the negation, or with `pPed->pos` for `pp`, the order is fixed.

So the source order of a commutative op's operands matters only through which one the function referenced first, the
"valued locals" effects are the counts in 3 and 6, and they're bounded: plain stack locals and globals don't move with
any count.

**Try:** for a swapped leaf pair, check the classes first: if the original loads the member before the global, or the
parameter before the local, the source can't be ours, so look for the operand being of another kind in the original
(a `static const float` for a literal, a local copy of a member, a parameter instead of a member). Within one class,
find which operand the original referenced first in the whole function and make that the earlier one: Android's
statement order, the component writes of a vector in another order (`v.x = ...; v.y = ...;` against the constructor),
a value read into a named local earlier, or the other argument order of a call taking both addresses. For pairs read
through pointers, count the distinct pointer locations read ahead (mod 4): reading a member through a getter or a
cached pointer instead, or one load fewer, moves it. Brackets and pads that fix it are still a FAKEMATCH. Not found:
what C2 compares (the counts point to a hashed key), and the static route was too slow: `C2.DLL` is block-reordered and
`x86\lowerflt.c` has a single assert. Since found (lgil, logged as `commute` lines, decompiling.md "Operand order"): C2 sorts a
commutative operation's operands by a rank whose low word hashes C2's own per-function symbol numbers, which it gives
in the order the IL first refers to symbols, from pools of 32 (locals and parameters 1-31, globals 32-63, its own
temporaries 64-95, more from 128 up), reusing freed numbers. That is rules 2, 3 and 6 above. Corrections: rule 1's
"global before local" holds only while the locals and parameters fit in 31 numbers (40 float locals put the last at
`$136`, ahead of any global); "anything through a pointer last" is the float lowering moving a first operand read
through a pointer behind a direct one, which doesn't happen to a bracketed one; the pointer counts of rule 3 and the
parity of rule 6 are the pointer's number modulo 4 or 8 in the hash.
