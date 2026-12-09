# 2026-11-15: solo93, inlined helpers in ImageFindFormat and the skin matrix update

**Done**
- `_rwD3D9ImageFindFormat` (7ffff0): draft 77 lines off to 1. The palette arm is an inlined helper, whose width,
  palette and height stay variables in the original's 12-byte frame (in the function, VC6 propagated `image->height`
  into the loop test), and the true-colour arm assigns width before pixels. The last return is `depth == 4` first.
  What's left is the order of two reloads at the pixel row loop's exit (height before the image in the original).
- `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0): the bone rows are written through an inlined helper's own pointer,
  stepped a row at a time. That gives the original's induction pointer bias (+28h) and store order: 229 instructions
  as the original, 8 lines off with registers masked (78 before), 355 bytes off (502). What's left is the scratch
  registers, one turn off in each loop.
- 752320, 816a80 and 7c8060 are register-only, but they're the operand-order and scratch-register cases their notes
  describe; I didn't change them. Bone transforms as inlined helpers (plain, or with the vector read into locals)
  don't change the generic blends' term order (7ca330: 24, or 53).

**Learned**
- symptom 2026-11-14-2355 (an inlined helper's parameters) also covers locals that the original keeps as variables
  where the draft's copy propagation removes them: the helper's locals stay.

**Next**
- 7ffff0's reload order and 7c78a0's scratch rotation both need VC6's choice of reload order and scratch registers,
  which no log line shows yet.
