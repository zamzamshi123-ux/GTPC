# Registers permuted round a switch can be one body per case label

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a draft with a `switch` in a loop is the original's code with the registers permuted, and the allocator's
log has a range that the switch's cases don't refer to (a pointer one other case reads through) coloured ahead of the
ranges the shared body does refer to. `CReplay::IsThisVehicleUsedInRecording` (45de40): `pPacket` 100, the buffer 86,
the offset 72, where the original has the buffer in ecx, the offset in edx and `pPacket` in esi. The shared body sits
under several `case` labels, and the asm has it once, its jump table sending every label there.

**Try:** give each label its own copy of the body (`case 1: if (...) return true; break; case 2: if (...) return true;
break; ...`). Registers are allocated before cross-jumping (2026-11-13-1204), so six copies count six times for what
the body refers to (the buffer, the offset and the index it compares with) and not at all for the pointer, and
cross-jumping then merges them into the one block the table points at. 45de40 matched with six, and only six: one body
under six labels, 1+5 and 2+4 leave the registers permuted, and three, four or five bodies are 155 bytes off, so here
the bytes decide the count. The labels' order changes nothing. The file's other switch over the same values, the
matched `FindSizeOfPacket`, is written the same way, a `return` for each label.
