# A flag test made into a bool gives a bitfield's byte read

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: data

**Symptom:** the original reads a flag as `mov al, [p]; shr al, 1; and al, 1` (or `mov bl, [p]; and bl, 1` for bit 0),
which looks like a bitfield, where Android tests a mask on a `UInt8` or `uint32`. Android's `return flags & MASK;` gives
`xor eax, eax; mov al, [p]; and eax, 1`, and `!= 0` or `(x >> 1) & 1` give 32-bit `shr eax`/`and eax` too. So drafts and
matches cast the array to a struct of bitfields, or read the word as a byte.

**Try:** let the bool conversion do the narrowing. `return flags[i] & ANFLAG_TRAFFICLIGHT ? true : false;` gives
`shr al, 1; and al, 1` and `... & ANFLAG_CROSSESROAD ? true : false` gives `and al, 1`, with Android's `UInt8 *` and enum
(CPathFind::TestForPedTrafficLight 44d480 and TestCrossesRoad 44d790, both still dual with VC10, #1503).
`(flags & ANFLAG_TRAFFICLIGHT) >> 1` gives the same as the first. A local `const bool b = mask & 1;` from Android's
`uint32` pass mask gives `mov bl, [eax+10h]` and `and bl, 1` (CCustomBuildingDNPipeline::CustomPipeRenderCB 5d6480,
#800, where the code read the word as a byte).
