# A switch on a byte read once into a local keeps the address separate, where a switch on the pointer folds the base into the load

Family: order

**Symptom:** a loop over packets has the original's `mov eax, [ebx+4]; mov ecx, [ebx]; lea esi, [ecx+eax]; mov al,
[esi]` (the address worked out into a register, then the type byte loaded through it), and ours coalesces the buffer
pointer's load with the packet pointer (`mov esi, [ebx+4]; mov al, [esi+ecx]; add esi, ecx`). Reading the packet
three times (in the loop test, for the pointer and in the switch) matched, and was tagged (#2781, 45f380).

**Try:** read the type once into a local in the loop test, compute the pointer separately, and switch on the local:
`uint8 Type; while (... (Type = buf[off]) != 8) { pPacket = &buf[off]; switch (Type) ...`. That gives the original's
four instructions exactly, the same as the three reads (cfb, 2026-11-25, #4129, with the same bytes and every
gate green). What doesn't:

- a switch on `*pPacket`, with pPacket computed after the test, or `pPacket[0]`, or `buf + off`: 2528 bytes off
  (0xd60). The byte load is CSE'd with pPacket's address and the base folds into it;
- pPacket assigned in the test (`*(pPacket = &...) != 8`, or a comma): 14 bytes off at +31.

So what the original had was a value read once and an address worked out on its own, not a triple read. When the
original loads through a fresh `lea` where ours folds the base into the load, look for the value being read into a
local of its own rather than through the pointer.
