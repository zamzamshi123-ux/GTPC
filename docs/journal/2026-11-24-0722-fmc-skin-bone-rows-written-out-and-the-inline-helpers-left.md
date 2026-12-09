# 2026-11-24: _rpD3D9SkinVertexShaderMatrixUpdate's bone rows written out, and the invented helpers and volatile reads left (fmc)

**Done.** FAKEMATCH cleanup step 2 (maintainer, 2026-11-24: "right bytes and readable code are enough"), for the
inlines outside their own header and the volatile reads. One tag goes: skind3d9.c's `sub_7c78a0_inline` (#2547), the
placeholder helper _rpD3D9SkinVertexShaderMatrixUpdate (7c78a0, VC6) wrote each bone matrix through. Its body is now
written out at each of the three loops, in a block of its own:

```c
{
    RwReal *constant = (RwReal *)&shaderConstantPtr[i * 3];

    *constant++ = result.right.x;
    ...
    *constant = result.pos.z;
}
```

What the helper gave VC6 was only the pointer's own scope (zsrv's rwt measured it on 2026-11-22): a pointer stepped
one constant at a time chains the twelve stores in address order and biases the loop's induction pointer by +28h, as
the original has them. skind3d9.c's try-func is 0 failed. The same pointer declared with the function's locals, or at
the top of each loop body, differs (rwt). #2547 keeps two tags, d3d9dxttex.c's and d3d9convrt.c's helpers.

## Tried and left

- **bacamera.c's macros (#2291).** Written out in place with the macros' named temporaries, with the products
  unbracketed, bracketed whole, or with the members bracketed, CameraSync and CameraBuildParallelViewMatrix both differ.
  The macros' text spelled out exactly as they expand, `(((cameraLTM->up).x) * ((scale)))`, matches. So what VC6
  needs is the scheduler count of paren nodes the tag describes, which only that bracketing gives.
- **#2668's volatile reads** (_rpD3D9VertexDeclarationInstWeights 752320, about 60 forms). Starting from 255 and
  subtracting in a second statement gives the D3DCOLOR remainder the original's bytes:

  ```c
  dst[2] = 0xff;
  dst[2] = dst[2] - dst[3] - dst[1] - dst[0];
  ```

  The same holds with the terms in any order, with a cast, with `-=` of the sum, or with the sum bracketed. But then
  UBYTE4N's plain remainder (752720) subtracts dst[1] ahead of dst[3]: `sub bl, [ecx-1]; sub bl, al`, where the
  original has `sub bl, al; mov al, [ecx-1]; sub bl, al`. The remainder's terms in any order, a cast, `*(dst + 1)`,
  brackets and `~(sum)` don't change that. Written the same way as D3DCOLOR's, it moves D3DCOLOR's site off again.
  With one statement (`- dst[1] - *dst`, `(RwUInt8)(...)`, `0xff - (sum)`) or with `-=` of each term,
  D3DCOLOR's first read folds into `sub bl, [ecx]`.
- **Not touched:** #2167, #2462 and #2892. Their notes record the inliner budgets and register colouring that rule
  out a written-out body (zsrv's rwt, fi, cpy4, cpy5), and nothing new reached them. #3382 and #3258 were zsrv's
  `inl`'s (PR #4063). The skin blends' volatile reads (#2715, #2762, #2799) and #3024's are rank choices that crQ and
  oprt measured; I didn't re-run them.
