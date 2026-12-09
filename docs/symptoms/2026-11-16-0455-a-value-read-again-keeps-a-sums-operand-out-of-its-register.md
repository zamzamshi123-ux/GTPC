# A value read again keeps a sum's operand out of its register

Family: locals

**Symptom:** a pointer worked out as base + offset comes out as `mov esi, [ebx + 4]; mov al, [esi + ecx]; add esi, ecx`
where the original has `mov eax, [ebx + 4]; mov ecx, [ebx]; lea esi, [ecx + eax]; mov al, [esi]`, and the scratch
registers that follow are one turn behind (the next `movzx` takes eax for ecx).

**Try:** in ours the base's load is coalesced with the pointer, so it takes no scratch turn. Reading the same byte again
through the full expression instead of the pointer keeps them apart and gives the `lea`: in 45f380's loop
`while (... && pAddress->field_4[pAddress->field_0] != 8) { pPacket = &pAddress->field_4[pAddress->field_0];
switch (pAddress->field_4[pAddress->field_0]) ...` gave the original's head and case 1's registers (FAKEMATCH #2781, no
row backs it). Reading only twice (through the pointer in either the test or the switch) changed the loop's layout
(2528 bytes off), and `*pPacket` or `field_4 + field_0` with one read kept ours; so did turning the add's operands round in the commute order (a +3 shift of the late temporaries put the field_0 read
first and changed nothing), so this isn't operand order.
