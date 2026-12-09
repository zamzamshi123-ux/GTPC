# A named pointer for only the writes and the `this` of a call swaps two CSE address registers

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a loop over `arr[index]` where cl keeps `index * size` and `&arr[index]` in two callee-saved registers
(ebx/ebp) the other way round from the original; the original reads members as `[ebx + arr + disp]` and uses the
other register only for some stores and a non-inlined member call's `ecx`. Swapping them can also move a block, when
a later reload's register decides whether a jump can skip it. Declaring the pointer at the loop's top and using it
for every access fixes the registers but turns `cmp byte ptr [ebx + arr + 10h], 2` into `mov al, [ebx+10h]; cmp al, 2`
and hoists the `lea`.

**Try:** a pointer local assigned just before the stores and used ONLY where the original uses that register (the
stores and the call's `this`), with the reads left as `arr[index]`. CStreaming::RequestModelStream (40cba0) matched
with `pToLoad = &ms_aInfoForModel[index]; pToLoad->SetStatus(...); pToLoad->RemoveFromList(); ...
pToLoad->ClearFlag(...)` (pToLoad is the DWARF's no-location local); reading IsFlagSet or GetNextModelOnCd through it,
or assigning it at the loop's top, breaks it again (32 combinations tried).
