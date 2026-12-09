# A no-code local's DWARF block starting at the next test's first instruction is the enclosing `if`'s body

Family: locals

**Symptom:** a local whose initialiser is only a cast (no instructions) sits in a DWARF lexical block whose range
starts at the first instruction of a test two lines below its declaration, so by
[11-20-1525](2026-11-20-1525-an-unused-locals-scope-is-the-lexical-block-whose-address-range-holds-its-lines-rows.md)'s
reading the block looks like that test's body, with the local inside it.

**Try:** the block is the enclosing `if`'s body, with the declaration first and the inner `if` after it: a declaration
with no code can't start a range, so the body's range starts at the next statement with code. lds3 (#3604) did this in
`FindReplacementUpgradeCB` (6d3490, Vehicle.cpp): the DWARF has `pAtomic` (8058) in a block and `pAssoc` (8061) in a
nested block that starts at the 8063 test, and the rows 8056, 8059:6/8, 8063:7 and 8065:21 are three separate ifs at
depths 1, 2 and 3 with the store at depth 4. Same bytes, and aud8 (#3609) found every piece backed:

```cpp
RwObject *FindReplacementUpgradeCB(RwObject *pObject, void *data)
{
    if (RwObjectGetType(pObject) == rpATOMIC)
    {
        RpAtomic *pAtomic = (RpAtomic *)pObject;
        if (!(CVisibilityPlugins::GetAtomicId(pAtomic) & VEHICLE_ATOMIC_UPGRADE))
        {
            RwObjectIdAssoc *pAssoc = (RwObjectIdAssoc *)data;

            if (CVisibilityPlugins::GetModelInfoIndex(pAtomic) != -1)
            {
                pAssoc->pObject = pObject;
                return NULL;
            }
        }
    }
```

Ours had been one `if` with the three tests joined by `&&` and the store through a cast of `data`.
