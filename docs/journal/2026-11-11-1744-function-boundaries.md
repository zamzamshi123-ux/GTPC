# 2026-11-11: three function boundaries in config/functions.csv

## Done

- Split 7f1920 `RwMatrixOrthoNormalize` (0x3e0) at 7f1930: RwMatrixOrthoNormalize is 0x10 bytes (`jmp` and 11 nops), and
  7f1930 is the SDK's static `MatrixOrthoNormalize` (0x3d0), as `nm` names it in rwcore.lib's bamatrix.obj. Its label
  `loc_7f1930` is `_MatrixOrthoNormalize` now, the name the C function has, so an external one resolves to the asm.
- Merged `sub_7cb828`, `sub_7cb8b0` and `sub_7cb929` into 7cb6a0 (`_rpSkinIntelx86MatrixBlend`, 0x2a0): two routines its
  `__asm` block calls and its epilogue, which it jumps to. The SDK's x86matbl.obj has the function as one 0x2a0-byte
  `.text` section.
- Folded `nullsub_102` (69259d, 0x73) back into 692550 `CTaskSimpleDuck::DeleteDuckAnimCB` (0xc0): it's the function's
  `ret`, a `mov edi, edi`, and its two jump tables, which only 692550 reads.
- Each merge or split edits `config/functions.csv`, `config/link.txt` and the asm files; the link's layout is unchanged.
- Accepted DeleteDuckAnimCB, `_rpSkinIntelx86MatrixBlend` and RwMatrixOrthoNormalize (with MatrixOrthoNormalize external,
  FAKEMATCH #457). MatrixOrthoNormalize is a draft, 0x13 bytes short.

## Learned

- Merging asm files can change their length: see
  [the cs: prefix](../decompiling.md#the-build-the-tools-and-the-toolchain-tools).
- [The `and eax` float tests](../decompiling.md#conditions-switches-and-branch-layout-flow) in
  MatrixOrthoNormalize.

## Next

- MatrixOrthoNormalize: the stack frame (two more dwords), one product's operand order in the first cross product, and
  vpW's scaled y and z kept on the x87 stack for the second cross product.
