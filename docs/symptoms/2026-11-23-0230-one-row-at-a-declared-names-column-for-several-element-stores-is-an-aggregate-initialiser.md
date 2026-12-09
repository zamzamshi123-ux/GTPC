# One row at a declared name's column for several element stores is an aggregate initialiser

Family: locals

**Symptom:** ours zeroes an array local one element a line (`orien[0] = 0.0f;` and so on), or with a chain, and libGTASA
has a single row for all the stores. That row's column is neither a line start nor an `=`.

**Try:** compare the column with the declarator's. When the stores of `T a[n] = {...};` are all at the declared name's
column, the declaration was an aggregate initialiser. Separate stores would each have a row on their own line, at their
own statement, and a chain would sit at an `=`
([11-22-2018](2026-11-22-2018-a-merged-chained-stores-row-column-sits-on-one-members-equals-so-the-rows-tell-a-chain-from-one-store-a-line.md)).
tgrA (no PR, 2026-11-23) found it at `CAutomobile::ProcessSwingingDoor` (6a9d70). libGTASA's row 6811:10 holds all three
zero stores of `orien` (`strd r5, r5, [sp, #24]` at 5591be, `str r5, [sp, #0x20]` at 5591c2), and 10 is `orien`'s column
in the declaration. Ours has it at 19, which is 10 plus the depth's 9. So the rows back Android's `float orien[3] =
{0.0f, 0.0f, 0.0f};`, which is what the tag's text already says the original had.

That doesn't close the tag. #1640's three assignments (Automobile.cpp:4916-4919) stay. The initialiser gives the same
three stores, but the last DotProduct then loads `m_vecMoveSpeed.x` after the forward vector's x, and the original loads
it first. That is a difference on cl's side (one release order, so no count changes it:
[11-22-1155](2026-11-22-1155-no-header-count-gives-a-backed-form-pcs-bytes-most-tagged-functions-have-one-release-order.md)).
Use the rule to back an initialiser elsewhere. Where cl gives the same bytes both ways, write the initialiser. tgrA's
note is on #1640.
