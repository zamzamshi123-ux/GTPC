# VC6: a call in the same sum outranks a product, and a named component outranks a loaded one

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: order

**Symptom:** a RenderWare (VC6) count plus a product, `n = f(); n += b * 3;`, comes out as `lea edx, [eax + ecx*2];
add ecx, edx` (the product folded into a lea on the call's result) where the original has `lea ecx, [ecx + ecx*2];
add eax, ecx`. Or a pointer plus a width, `col1[k] = origin[k] + width`, comes out as `lea ebp, [edx + eax]` where the
original has `[eax + edx]` (width first).

**Try:** read the sum's `commute` line. A computed operand outranks a single one, and a call counts 7 more registers,
so writing the call into the same statement, `n = f() + b * 3;`, puts the call's result first and the product is worked
out on its own (`_rpD3D9SkinVertexShaderAtomicRender`, 7c8060: the constants' sum at both sites). For two single
operands, a value read through a pointer becomes a C2 temporary ranked 64 times its number, which always beats a named
local's 32 times: so for the local to come first the other operand must be a named local too, first used earlier.
Reading the origin's components into `r, g, b, a` before width is worked out matched `assignindex` (80b5d0) and
`addvolume` (80b730); the box's own members as the corners got the order but a spilled member then kept its slot in
the box, a frame 4 bytes short.
