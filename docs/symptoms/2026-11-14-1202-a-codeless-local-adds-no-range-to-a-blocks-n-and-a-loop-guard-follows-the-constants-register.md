# A codeless local adds no range to a block's n, and a loop guard follows the constant's register

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a colour-log tie (symptom 1113's formula) needs one more int range referenced in a block, and the block's
instructions are already the original's but for the registers. Or a counted loop's first test reads the size into a
register and compares it with `mov reg, 1` (`mov ecx, [eax]; mov ebx, 1; cmp ecx, ebx`) where the original has
`cmp dword ptr [eax], ebx`.

**Try:** a name for a value the block already computes doesn't add a range: in 6513a0's GETOUT block (n=5) `const int
animId = pAnim->GetAnimId();`, `CAnimBlendAssociation *pAssoc = pAnim;`, `const int animGroup =
pVehicle->pHandling->AnimGroup;`, an `(int)` cast and non-const f/fMod/t all leave n and every prio as they were (the
copies are folded before the priorities). The range the original has must carry code, so look for it in another block.
For the guard, don't change the loop: in a tiny case (a 1 tested against memory four times, then `for (int i = 1; i <
s->n; i++)`) cl gives `cmp dword ptr [esi], ebx` by itself once the constant 1 has a register, with the guard a cost-0
`sub` use of the 1 either way; 695090's guard is the immediate form only because its 1 is dropped (prio -107 against
-99).
