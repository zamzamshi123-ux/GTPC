# A loop variable whose block declaration comes before the header was declared in the enclosing block; scalar scope moves are free

Family: loops

**Symptom:** our loop is `for (int i = 0; ...)`, and libGTASA's DWARF puts `i` in a `DW_TAG_lexical_block`, as a
`for`-init would be, but its `decl_line` is a line or more before the loop's header.

**Try:** declare it in the block around the loop (an `if` body, an `else` arm or an outer loop's body) on that
earlier line, and write `for (i = ...)`. Under r15c a `for`-init declaration gets a block of its own with the header's
line ([11-20-0711](2026-11-20-0711-r15c-gives-a-for-init-declaration-its-own-lexical-block-so-a-function-level-loop-variable-was-declared-before-the-loop.md)),
so an earlier line in a block means the variable belongs to the enclosing block (lps3 #3566). `CPedGroup::Teleport`
(5f7ad0, lps4 #3572) has `i` in the if body's block on 3496 and the header on 3497, at depth 2:

```cpp
if (pLeader && !pLeader->m_nPedFlags.bInVehicle)
{
    int i;
    for (i = 0; i < CPedGroupMembership::LEADER; i++)
    {
```

lps3 and lps4 moved loop variables in 90 untagged functions this way (66 and 24), to function scope or to the
enclosing block, and every scalar or pointer move gave the same bytes under cl, including in the eleven count-fragile
units. aud5 (#3575) found all 12 enclosing-block cases backed. That extends the 6-of-6 scalar result in
[11-19-2311](2026-11-19-2311-invented-locals-against-the-dwarf-half-go-renames-are-free-and-a-scalars-scope-is-free-where-a-cvectors-isnt.md),
whose CVector exception still stands. lps3/lps4 left three loops alone as a block declaration sitting lines before
the header, but two of those readings were wrong (aud6): in CColStore::Shutdown (`i` L59, header rows 59:2/18/42) and
CVehicleModelInfo::ReduceMaterialsInVehicle (`i` L3041, header rows on 3041) the header is on the declaration's own
line, so their `for (int32 i = 0; ...)` is backed as written; in CEntity::GetIsBoundingBoxOnScreen `i` has a
const_value (the loop is unrolled), so its header has no row and the gap can't be read. Likewise a loop that libGTASA
has one level deeper than ours needs the surrounding `if` structure first. ComputeFleePedResponse's loop became an
`else` arm in epi4 (#3576):

```cpp
else
{
    int i;
    for (i = 0; i < CPedGroupMembership::MAX_NUM_MEMBERS; i++)
```
