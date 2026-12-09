# VC6 narrows a constant and/or to a byte op, so a dword one is inline asm

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: tools

**Symptom:** RenderWare code ands or ors a dword with a mask that touches one byte (`and eax, 0FFFF7FFFh`,
`or eax, 8000h` round MXCSR in d3d9device.c), and every C spelling gives `and ah, 7Fh` / `or ah, 80h`.

**Try:** it's inline asm in the original. VC6 (C2 13.00.9044, /O2 /G5) narrows every such C operation, on a local between
two `__asm` statements (`&= ~0x8000`, `& 0xFFFF7FFF`, through a copy), on a parameter and on a global alike, so only
the assembler writes the dword form (#993; test file in the PR's journal).
