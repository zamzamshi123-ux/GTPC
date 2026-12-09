# A rowless load of a global's address sits on its first use's row

Family: locals

**Symptom:** libGTASA's DWARF has a pointer local initialised from a global buffer (`T *p = (T *)Global;`), and its
declaration line has no row, so it reads like a bare declaration assigned later
([11-20-0709](2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md)).

**Try:** look at the line that first uses the local. Clang loads a global's address (a GOT or literal-pool load) where
it is first needed, and that load takes the use's row, so a rowless declaration line with an address-constant
initialiser is still consistent with the initialiser written there. `ClumpCollisionStreamRead` (41b1d0,
CollisionPlugin.cpp; lds #3591): the DWARF declares `pBuffer` on 109 (in r6) and the PC_Scratch load shows only on
110:2, the `RwStreamRead` that passes it. The DWARF's `pColTag` (117, no location) and the `ColTag` struct (66-70) fix
the rest. The second and third versions' loaders have rows at columns 57 and 62 on 148 and 156: a member access's row is
at the member name's column
([11-20-0048](2026-11-20-0048-a-products-member-load-columns-give-its-operand-order.md)), and the `-` at the operator's,
so the two columns fix the length of the argument text in front of them. Only this form, of the splices tried, gave both
(ours had 64/78):

```cpp
uint8 *pBuffer = (uint8 *)PC_Scratch;
RwStreamRead(pStream, pBuffer, len);
...
ColTag *pColTag = (ColTag *)pBuffer;
...
pBuffer += sizeof(ColTag);
...
    CFileLoader::LoadCollisionModelVer2(pBuffer, pColTag->size - 24, *pColModel, NULL);
```

cl gave the same bytes. The `pBuffer +=` step has no row of its own, so where it was written isn't shown (the source
comment says so).
