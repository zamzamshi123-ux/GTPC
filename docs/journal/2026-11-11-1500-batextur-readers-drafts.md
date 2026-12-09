# batextur's readers and mipmap builders, as drafts

## Done

- Drafts in `batextur.c` (#364) for the rest of what was in asm. All are static in the SDK's object and defined
  non-static here, as the asm's callers need their names:
  - `TextureRasterDefaultBuildMipmaps` (7f5140), 0x17 bytes short.
  - `PalettizeMipmaps` (7f44c0), 10 bytes short.
  - `TextureDefaultRead` (7f40f0), with TextureDefaultNormalRead written out in it, 0x83 bytes short.
  - `TextureImageReadAndSize` (7f4690), 0xe bytes short.
  - `TextureDefaultMipmapRead` (7f4ae0), 0x7a bytes short.
- PalettizeImage is a macro, as the original inlines it twice and a static helper has no place in the nonmatching link.

## Learned

- PC's PalettizeMipmaps differs from Android's in three ways:
  - it calls the public `RwPalQuant*` API, whose struct takes 0x4000 bytes of stack;
  - it tests both palettes on every pass;
  - it copies `(1 << depth) * sizeof(RwRGBA)` bytes.
- The name buffers are 256 bytes. The truncation checks have RwTextureSetName's form, `>= size`.
- The original inlines more than cl does, even with `__inline`: TextureDefaultNormalRead, RwTextureCreate and
  RwTextureSetName in TextureDefaultRead, and PalettizeImage in ReadAndSize. A static helper the original inlined
  is undefined in the nonmatching link, so write it out or make it a macro.
- What's left in each draft is the register saves of docs/decompiling.md's 9044 rows: everything is pushed on entry,
  and each failure gets its own epilogue.
