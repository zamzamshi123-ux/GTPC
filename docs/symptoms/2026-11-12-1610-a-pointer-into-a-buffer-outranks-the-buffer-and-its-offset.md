# A pointer to the current packet outranks the buffer and its offset in the allocator

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** `CReplay::IsThisVehicleUsedInRecording` (45de40) has every instruction of the original with the registers
permuted: the buffer in edx, the offset in esi, the packet pointer in ecx, the switch value in edi and Index in ebx,
where the original has ecx, edx, esi, ebx and edi. 29 bytes.

**Seen:** the allocator log (docs/decompiling.md#the-register-allocator), on a scratch file holding only this function
and FindSizeOfPacket, which gives the same registers:

```
tv253 (the type)       prio=132 -> eax
tv167 (packet pointer) prio=100 -> ecx
tv233 (buffer)         prio=86  -> edx   prefer: ecx:1
_Offset                prio=72  -> esi
tv213 (switch value)   prio=72  -> edi
tv182 (case 4's byte)  prio=64  -> ecx
_Index                 prio=-40 -> ebx
```

For the original's registers the buffer and the offset have to be coloured before the pointer (the buffer then takes
ecx by its preference, the offset edx, the pointer esi), so the pointer's priority has to fall below 72, and Index has
to take edi before the switch value does, which a range at -40 can't. The pointer stays at 100 in every form tried:
declared at the top of the function, of the loop or inside case 4, as `pBuffer + Offset`, as a `CPacketVehicleUpdate *`,
the switch on a `Type` local, the comparisons turned round, case 4's byte in an int or uint8 local, `Index + 1`, and the
buffer stepped by hand in the outer loop. Without the pointer (`pBuffer[Offset + 3]` in case 4) Index gets edi and case
4's byte bl, as in the original, but the offset then outranks the buffer (104 against 102) and there's no pointer, so
the original's code has one. Declaration order, 1 to 56 declarations ahead of the function and CReplay::Buffers' symbol
number moved by 63 change nothing, as the allocator doesn't use symbol numbers.

**Try:** for a register permutation like this, read the `node` lines first and work out which ranges have to swap
places. Here the vehicle case's comparison value ends up in the pointer's register and has no range of its own in the
log, so it's probably part of the pointer's range (not confirmed): a form that gives it its own range is the next thing
to look for.
