# VC6: a zero stored ahead of the first test is a counter set at its declaration; a flag TRUE there, with an early return, keeps it in a register

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: locals

**Symptom 1:** a large RenderWare function whose original stores a zero register into a stack slot right after its
first loads, ahead of the first error test (`mov eax, [ebx+28h]; mov [esp+18h], edi; cmp eax, esi`), where VC6 has
no such store; the slot is next read hundreds of instructions later, as a running total (`mov edi, [esp+18h];
add edi, ecx; mov [esp+18h], edi`). Seen in `RxLockedPipeUnlock` (805f40, p2define.c), whose `totalOutputs = 0;`
sat just before the outputs loop.

**Try:** `RwUInt32 totalOutputs = 0;` at its declaration, with the later assignment dropped. VC6 then stores the
zero where the original does, and the function went from 1287 to 1144 bytes off (more came from the inlined
size helper: see that function's comments). As in docs/symptoms/2026-11-12-1256-*, look for a slot the original
zeroes long before its first use, find the local that slot holds where it's next read, and initialise that local at
its declaration.

**Symptom 2:** a RenderWare function with a success flag (`result = TRUE;` after a memset, `result = FALSE;` in
error arms, then `if (result) { ... } return result;`) where the original keeps the flag in ebp and a zero in edi,
and VC6 keeps the flag in eax and a 1 in a register of its own. Seen in `_NodeCreate` (806de0, p2define.c).

**Try:** `RwBool result = TRUE;` at its declaration together with Android's `if (!result) { return FALSE; }` ahead of
the body: VC6 then gives every register the original's (228 to 132 bytes off, all of it at the end). Each alone
changes nothing, or makes it worse: with the `if (result)` wrapper, the initialiser at the declaration moves the flag
into a stack slot (VC6 shares it with the RwError's pluginID) and nodespec into ebp, whatever the order of the four
declarations (144 forms). What's left is the early return's own `xor eax, eax` epilogue, where the original branches
to the shared one (`cmp ebp, edi; je` to `mov eax, ebp`); `return result;` there is the same.

**Not solved, also seen in RxLockedPipeUnlock:** the original puts every RwError of the function in one stack slot,
those of the RWERRORCOREs inlined from PipelineUnlockTopSort included (and its TopSortData in a slot it shares with
an inlined loop counter), so it can cross-jump one inlined error into another (`push 24h; jmp`). VC6 gives each
inlined RWERRORCORE a slot of its own, which leaves its frame 0x20 bytes where the original's is 0x14. The helper as
`static`, `static __inline` or `__forceinline` gives the same.
