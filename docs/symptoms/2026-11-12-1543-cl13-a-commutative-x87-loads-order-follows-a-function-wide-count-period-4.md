# cl 13: a commutative x87 add's load order follows a function-wide count, with a period of 4

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: floats

**Symptom:** `fld a; fadd b` where the original has `fld b; fadd a`, both operands in memory, in a function whose other
bytes match, and no form of the statement itself changes it. It narrows 2026-11-11-0000 ("the accesses ahead of an
operand's first use"): statements placed *after* the add, even after the loop that holds it, flip it just as well.
Seen in `CCheckpoints::Update` (7229c0), where the original adds `m_multiSize` to `m_pointDir` as m first for x, y first
for y, m first for z, and `CMenuManager::AdditionalOptionInput` (5773d0), whose draft note already found that deleting
code further down gives the original's order.

**Seen**, in scratch files compiled with cl 13 at `/O2` (struct `V { float x, y, z; void N(); }`, a loop over
`arr[i].p.x += arr[i].m; ... .y ...; ... .z ...; arr[i].p.N();` and k statements `gI[j] = 7;` with a different j each):

- The three adds' orders cycle with k, period 4, as v-first `vvv`, then `mvv`, `mvm`, `mmm`, `vvv` again. The same k
  ahead of the loop, inside it ahead of x, or after the loop give the same cycle: where the statements are doesn't
  count, only how many.
- A store to a distinct location counts 1 (`gI[j] = 7`, `gA = 7`, `gF[j] = 2.5f`); repeated stores to one location
  count once (dead stores are gone first); calls (`ext()`, `ext(j)`, `printf("s%d")`), reads (`ext(gI[j])`) and unused
  constant locals count 0 (or 4); `if (gI[j]) ext();` counts 2; brackets round a sum (`z = (z + m)`) and a single-store
  select in place of an if/else's two stores move it too.
- With nothing else changed, the 125 forms of the three statements (`+=`, `a = a + m`, `a = m + a`, each bracketed or
  not) only ever give the monotonic patterns `mmm`, `mvv` and `vvv` in `CCheckpoints::Update`; `mvm`, the original's,
  needs a change elsewhere in the function. In the real file three stores of a global after the loop, with z's
  brackets, give the original's three adds; the if/else in the type-6 and type-7 blocks written as one
  `m = rot ? m + c : m - c` store each also does (with Android's plain `+=` for z), but changes those blocks' code
  (`fst` and no reload where the original has `fstp` and reloads, so the original has two stores there).

**Try:** nothing local to the add will move it. Compare the whole function's statements with the original's for a
difference that leaves the code alone but changes the count (an if/else's two stores against one, a temporary, a
dead store, brackets elsewhere). Brackets or pads found this way are a FAKEMATCH, as they don't explain the original.
