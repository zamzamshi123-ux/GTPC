# A loop cl unrolls whole turns an unrelated x87 add round: write the statements out

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: floats

**Symptom:** one commutative x87 add of two members of `this` loads its operands the other way round (`fld [esi+64h];
fadd [esi+68h]` for `fld [esi+68h]; fadd [esi+64h]`), every other byte of a large function matches, nothing about the
statement changes it, and deleting code far below it does. The original's order is the plain one (the operand first
referenced last is loaded first, 2026-11-12-1732's rule 2), and ours is the odd one. Somewhere in the function the
original has the same few instructions repeated a fixed number of times with consecutive constant offsets
(`cmp byte ptr [esi+45h], 0` ... `[esi+49h]`, each with its own two stores), with no loop counter anywhere.

**Try:** if the draft has that repeated code as a small `for` loop over a constant count, which cl unrolls completely into
the same bytes, write the statements out one by one instead. `CMenuManager::AdditionalOptionInput` (5773d0, 6544 bytes)
had `for (i = 0; i < 5; i++) { if (m_field45[i]) strcpy(BlipText[i], "FEM_ON"); else strcpy(BlipText[i], "FEM_OFF"); }`
twice; with both written as five `if`/`else` pairs with constant indexes it matched, and the first inlined
`CalculateMapLimits`, two thousand lines of assembly earlier, adds `MAP_OFFSET_X + NEW_MAP_SCALE` X first. One loop
written out and the other left is still 4 bytes off: both have to go. It is the difference that 2026-11-12-1543 (a
function-wide count) and 2026-11-12-1612 (deleting both loops gives the original's order) were looking for; why the
loops count isn't measured here (they add an index variable and indexed accesses that the unrolled code no longer
shows). So before counting stores or adding pads for a swapped x87 pair, look through the whole function for a loop the
listing doesn't have.
