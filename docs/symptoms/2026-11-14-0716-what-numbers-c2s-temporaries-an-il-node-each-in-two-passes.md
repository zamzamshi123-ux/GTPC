# What numbers C2's temporaries: an IL node each, in two passes, and which getters count

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a draft is off only by the order of a `+=`, a sum's terms or a product's factors, the `commute` line ranks
the two operands by C2 temporaries (`tvN`, `[tvN+0]`) or the front end's (`$T`), and the question is what in the
source would move a number by 1 to 7 without brackets or unused locals.

**Seen** (cl 13, the build's flags, small units compiled one construct at a time with the logging compiler, reading
the `tv` numbers of every `commute` line of the function; one construct added before, between or after a straight-line
common subexpression and two loops):

- There are two passes. A straight-line temporary (a common subexpression's value or address) is numbered in source
  order: only what comes before its statement moves it. A loop's strength-reduced pointers are numbered after the whole
  function's straight-line temporaries, so the same construct moves them by the same amount whether it's written before
  the loop, between two loops or at the end of the function.
- What counts is the IL nodes, about one each: an arithmetic operator, a conversion, a member's address and its load
  through a pointer, a compare, a bracket's `paren`, a named float local's value. Measured deltas to the next temporary:
  `use(g1);`, `use(k);`, `g1 = k;` 0; `use(g1 * k);` 1; `use(g1 * k * g2);` 2; `use((g1 * k) * g2);` 3;
  `use(m_fA * k);` 4 (through `this` or a local pointer alike); `float t = g1 * k; use(t);` 2, `const` the same;
  `use((float)n * k);` 2, `n * k` the same; `int j = n * 3; use((float)j);` 2 and `int j = 0; use((float)j);` 0;
  `if (m_fA > k) use(g1);` 4, written `k < m_fA` the same; `x ? g1 : g2` and the if/else into a local the same (4,
  and 8 to the loop's).
- Getters: an inline returning a float is one node more than the member read (`return (m_fA);`: 5 against 4), and one
  whose return isn't bracketed (`return m_fA;`) also opens a pool, 32 more for every temporary after it even when the
  call is at the end of the function (mod 4 and mod 8 the same, not for a 64N rank). An inline returning a reference
  adds nothing: `GetPos2().x * k` (`return m_matrix->pos;`), `m_matrix->pos.x * k` and a `const CVector &` local for it
  are all 7; `CCover::Update` (6997e0) gives tv679/683/687 with `GetMoveSpeed()` or `m_vecMoveSpeed` and with
  `GetUp().z` or `.zz`. `GetPosition()` written with `?:` adds a common subexpression of its own (one more `tv`).
- Inline calls: `Sq(m_fA - k)` (by value), `SqR(m_fA - k)` (by `const float &`) and `float t = m_fA - k; t * t` all
  add 5; written out, `(m_fA - k) * (m_fA - k)` is a common subexpression and adds a temporary. `DotProduct(a, b)` and
  its sum written out add the same to the straight-line temporaries (55) and differ by 3 for the loop's.
- No change: `a * 2.0f`, `a + a`, `a / 2.0f`, `a * 0.5f`, `-a` and `0.0f - a`; `+=` against `= a +`; the operands'
  order inside a statement.
- The front end's `$T` (the locals pool, ranked by number, or mod 8 when read through) follow other rules: every named
  local anywhere in the function is one more, a `?:` `GetPosition()` is one more for the `$T`s after it, a by-value
  `CVector` temporary two or more, an inline's float parameters none (their numbers are freed and taken again). Freed
  numbers make the steps uneven: in `CCam::Process_AttachedCam` (512b10) the first `+=`'s `$T`s for Source and the
  position are 22 and 23; one initialised int at the top makes them 24 and 23 (the other way round), two make them 24
  and 25.
- A getter's bracketed return shows in the code where its value goes to a call argument: `CAESoundManager::Service`
  (4f0000) gets the original's operand order with no brackets from `m_ListenerVolume` read directly at the three
  `SetChannelVolume` calls (as Android's text and the DWARF, which lists no inline there), but the argument is then
  copied with `mov` where the original has `fld`/`fstp`, so the original called the getter. A one-instruction getter
  missing from the DWARF's inlined calls isn't evidence it wasn't called.

**Try:** read the pair from the `commute` line, decide which pass numbers it (a loop's pointer or a straight-line
temporary) and how many nodes it needs, then look for that many natural nodes: a float getter for a member read
(or the other way round) where the original's DWARF lists the inline and the value isn't a call argument, a
`?:` getter, an inline call where the draft repeats an expression, a named local the DWARF has. Reference getters,
`const`, the spelling of a constant factor and operand order within the statement can't move it. For a loop's
pointers the node can be anywhere in the function; for a straight-line temporary it has to be ahead of it.
