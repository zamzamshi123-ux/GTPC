# VC6: one flag test gives a memory compare or a load, by register

Family: locals

**Symptom:** the original compares a structure's flag in memory (`cmp dword ptr [esi + 18h], ecx` against a zero in
ecx, or `cmp dword ptr [edx + 18h], 0`), and ours loads it first (`mov r, [p + 18h]; test r, r`). It looks like
another spelling or another field type. Seen in `_TriStripStripTris` (759790), whose EDGEAVAIL tests `!tri->used` on
an RwBool field.

**Not the spelling:** this file's matched functions compile the same text all three ways. TriStripMarkTriUsed
(75a250) has `!tri->edge[i]->tri1->used` as `cmp dword ptr [eax + 18h], edi`, with the zero in edi (newTri's NULL,
live there). In TriStripFollow (75a370), one EDGEFREE2 expansion (`(e->tri1 && !e->tri1->used2) + (e->tri2 &&
!e->tri2->used2)`) gives `mov ecx, [eax + 1Ch]; test ecx, ecx` for the first term, loaded into the term's own result
register, and `cmp dword ptr [eax + 1Ch], 0` for the second, where the pointer's register is the term's result.
libGTASA's DWARF has the field as RwBool, as declared. `!= NULL`, `== FALSE` and `NULL !=` fold to the same IL
(hd17).

**Try:** read the registers around the test, not its text: a memory compare against a register means the zero has a
register there, and one against an immediate means the register the load would use isn't free. Look for what the
colouring gives those ranges.
