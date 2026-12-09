# 2026-11-17: 754e20, _rpD3D9VertexDeclarationInstTangent matches

**Done:** `_rpD3D9VertexDeclarationInstTangent` (754e20) matches its SDK object (byte-identical to the exe) and is
accepted. It was a draft at 206 / 94 (rank-drafts, plain / registers and slots masked). Two parts are tagged FAKEMATCH
under #3024:
- `RwV3d *ta, *tb, *tc` set to `&tangents[a/b/c]` ahead of the edge block, with every block's update going through
  them: 206 / 94 -> 26 / 7;
- the x block's cp.y read through `*(volatile RwReal *)&cp.y`: 26 / 7 -> 0 / 0.

**Learned:**
- The colouring problem the old notes describe (tangents in ebp for the whole function, meshHeader in ebx, no
  `[esp+2ch]` spill, minVert hoisted in the strip arms, c*12 in ecx) all went at once with pointers made once per
  triangle. None of the earlier forms tried pointers there. Making the pointers only in the z block (203 / 92) or
  only inside the if blocks (203 / 92) gives just the z block's `lea`s. This was found by trying forms one at a time,
  not with the colour log (the vc6spill / r754b helpers aren't on this machine).
- With the pointers in, the frame is right too. cp gets the bottom slots once the x block's cp.y has a memory
  reference (the old note's "cp needs more memory references than the edges").
- The x block's last shape (the SDK stores cp.y and reads it back while the y and z blocks keep cp.y on the FPU
  stack) has no plain form: `cp.y / cp.x` is 23 / 4 (no store, `fdivrp`), and brackets, a recip local, `*=`, pointer
  or array reads of cp.y and a block copy fold back to 26 / 7. Only a volatile read gives the store.
- The identical-arms `?:` (#2993) on numIndex, indices, minVert (on `n & 1`), n++ (on `a == b`) and tangents (on the
  fabs tests) made nothing better (206-212). A `goto` to the loop's end in place of `continue`, a `while` loop, and
  unsigned n / numIndex made no difference either.

**Next:** #3024: a natural form for the x block's cp.y store, if there is one.
