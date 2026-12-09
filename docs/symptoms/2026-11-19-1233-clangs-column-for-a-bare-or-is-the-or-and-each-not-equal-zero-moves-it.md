# clang's column for a bare `a || b` is the `||`, and each `!= 0` or `!= NULL` moves or adds one

Family: tools

**Symptom:** an `||` of two values tested against zero is written with `!= 0` (or `!= NULL`), and libGTASA's row
for the line has one column fewer, or its `||` further left, than ours compiled with r15c.

**Try:** drop the comparisons the rows have no column for; cl 13 gives the same bytes. With bare operands the `||`
row is at the `||`; `a != 0 || b != 0` puts it 5 columns further right.

- `CGangWars::UpdateTerritoryUnderControlPercentage` (443de0, #3424): row 1615's column 27 is exact for
  `if (TotalEnemyStrength || PlayerStrength)` (0 hunks). ld3 had listed the `!= 0` form as a contradiction because
  Android's order of the two operands moved the bytes (0x1a5 against 0x1a0).
- `CCoverPoint::CanAccomodateAnotherPed` (698e70, #3431): row 1188 has columns for the test, the `||` and the second
  load, none for a `!=`, so `return m_pPedsUsingThisCover[0] == NULL || m_pPedsUsingThisCover[1];`, same bytes, also
  in `CCover::Update`'s inlined copy.

Swapping an `||`'s operands does change cl's code (ld3), so fit the columns, not the order.
