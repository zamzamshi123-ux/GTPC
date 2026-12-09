# VC6: a missing scratch turn where the base register is held is a reload of that base

Family: locals

**Symptom:** a RenderWare draft (VC6) is a few instructions off from one load on, with eax, ecx and edx one turn
behind the SDK object's ([11-15-0625](2026-11-15-0625-vc6-hands-out-eax-ecx-edx-round-robin-to-temporaries-the-colourer-left.md)),
and the missing round-robin pick would have to take a register (here eax) that a coloured range holds right up to the
load that follows: the load reads through that register, as in `mov ecx, [eax]`. No pick can take a register that's
still held, so no extra statement or dead code ahead of the load can supply that turn.

**Try:** a missing pick that takes a held register has to be the load's own base, read again from memory once the
coloured range has died: a reload of the local from its stack slot that a later pass removes. Check this with a volatile read of the local in that
expression (`(*(T * volatile *)&local)->member`): if it gives exactly the original's registers with one extra
`mov reg, [slot]`, the turn is placed. In `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) it does: dispatch edx,
matrix ecx, desc edx, base raster eax, 3 off masked (the kept reload). VC6 forwards every non-volatile re-read of the
local from the register (casts, `(&x)[0]`, `*&x`, an address taken), and no pass that deletes such a reload has been
found, so the form stays a draft. Tools: ida/vc6rot/kit/rothook.py.
