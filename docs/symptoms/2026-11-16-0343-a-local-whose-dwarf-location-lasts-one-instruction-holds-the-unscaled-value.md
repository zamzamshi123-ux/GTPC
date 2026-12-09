# A local whose DWARF location lasts one instruction holds the unscaled value

Family: locals

**Symptom:** the original computes a scaled value and copies it at once into a callee-saved register
(`shl eax, 0Bh; mov ebp, eax`), keeps that register for later calls' arguments, and the draft's local holding the
scaled value (`size = GetCdSize() * 2048;`) has no copy and other priorities.

**Seen:** 40c6b0 `CStreaming::ConvertBufferToObject`. libGTASA's location list for `size` is `DW_OP_reg1` for
`[2d3000, 2d3004)` only: r1 is the GetCdSize() load, consumed by the `lsls r5, r1, #0xb` at 1629:24, and r5 (the byte
length) is what LoadCol, LoadIpl and CVehicleRecording::Load get later. So `size` is the sector count and the byte
length is written `size * 2048` at each use; clang keeps it in r5 as no store can change `size`.

**Try:** `size = pHasLoaded->GetCdSize(); memInfo.start = ...; memInfo.length = size * 2048;` and `size * 2048` as
each call's argument. cl 13 makes the product a CSE temporary (tv516) with its own copy (`mov ebx, eax`), as the
original has: 105 -> 96 masked instructions. The draft's registers are still in the wrong order, as the new temporary
is coloured after the pointer offset (tv512 85, pStream 84, tv516 78).

**Rule of thumb:** before taking a local for the value it holds in the asm, read its location list: a range that ends
at the next instruction says the variable held the operand, not the result.
