# batextur's RwTextureRead, mipmap names and the module's open and close

## Done

- `RwTextureRead` (7f3ac0, #364) matches. The texture found and the texture read share one `return texture`, inside
  an `if`/`else`, and the missing mask name is printed as `"(null)"`, not `"NULL"`.
- `TextureDefaultMipmapName` (7f4080) and its inline `CalculateIndexCharacter` match. They're Android's, with the
  index character set in an `if`/`else`. The table has an alias row to unk_8846d8.
- Three drafts:
  - `_rwTextureOpen` (7f3ea0), the original's size and 7 bytes off. It's compiled in the matching build, as it's what
    refers to TextureDefaultMipmapName.
  - `_rwTextureClose` (7f3d00) and `TextureDefaultFind` (7f53d0), under NONMATCHING.
- `rwTextureGlobals`'s fields at 0x24 and 0x28 are Android's `scratchMem` and `scratchMemSize`, an `RwInt16`: Open and
  Close clear it with a word store.

## Learned

- RwTextureRead with early returns pushes `edi` only after the first test, where the original saves it on entry. One
  `return texture` at the end gives the original's prologue and layout.
- Open's first failure jumps to the third failure's `return NULL`, where the original keeps a copy in place. That's the
  9044 row of docs/decompiling.md that RwTextureStreamRead hit.
- In the original, Close inlines `RwTexDictionaryDestroy` and Find inlines `RwTexDictionaryFindNamedTexture`. cl calls
  them, so both drafts are short. With Destroy's body written out in Close, only the register saves differ (34 bytes).

## Left

- Free in #364: `TextureDefaultRead`, `PalettizeMipmaps`, `TextureImageReadAndSize`, `TextureDefaultMipmapRead` and
  `TextureRasterDefaultBuildMipmaps`. They're still in asm and declared `extern` in batextur.c.
