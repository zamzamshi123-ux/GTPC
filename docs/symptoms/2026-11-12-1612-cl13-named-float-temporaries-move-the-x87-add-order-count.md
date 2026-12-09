# cl 13: float locals that compile to nothing move the function-wide count behind a commutative x87 add's load order

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: floats

**Symptom:** a commutative x87 add with both operands in memory loads them the other way round from the original
(`fld a; fadd b` against `fld b; fadd a`), the rest of the function matches, and no form of the add's own statement
fixes it (the mechanism of 2026-11-12-1543-cl13-a-commutative-x87-loads-...). Seen in `CCheckpoints::Update` (7229c0),
whose three `m_pointDir.{x,y,z} += m_multiSize` adds came out as x m-first, y and z vector-first where the original
has m, v, m.

**Seen**, in the real file at `/O2`: a single-use float local that holds a test's operand, which the compiled code
doesn't change at all (`float distSq = x * x + y * y; if (distSq <= ...)`, `float sizeSq = m_fSize * m_fSize;`,
`float minZ = playerPos.z - 0.75f; if (m_pos.z > minZ)`), moves the adds' orders as much as an extra store does. Over
all 32 subsets of those five locals (the two distance tests of the type-7 and type-8 blocks, plus minZ) with Android's
three plain `+=`, three give the original's order exactly (distSq in both blocks and minZ, with sizeSq in one block or
both), and none without minZ does; with the bracket that was the draft's workaround round z's sum, only distSq in both
blocks plus minZ does. The orders with one local are m,m,v; two to three locals often also drop the `lea ecx, [esi - 8]`
the original shares between x's add and `Normalise`, so the count changes more than the three adds.

**Try:** when a function has this symptom, sweep subsets of single-use locals over values the code already computes
(distances, squared sizes, limits), as one batch, with the add statements in Android's form. A match found that way is a
FAKEMATCH (#2038 for Update), as nothing says the original had those locals, but it does turn the draft into a match
with Android's form for the adds. It did nothing for `CMenuManager::AdditionalOptionInput` (5773d0): see
2026-11-12-1612-cl13-additionaloptioninput-add-order-is-not-a-period-4-count.
