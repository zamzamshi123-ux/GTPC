# 2026-11-11: RenderWare drafts under VC6, first batch (rw16)

**Done**
- Measured every RenderWare draft in a VC6-built file by address with `/DNONMATCHING` (195), took out those nrw1 to nrw4,
  rw15 and fm9 hold (128 left), and started on the ones whose whole file can be done at once.
- baimage.c: `ImageStraightCopy` (803790) and `ImageConvertDepth` (803840) are `static` again, as in Android and the SDK,
  which closes `ImageConvertDepth`'s half of #794. With them VC6 inlines as the original does, and `RwImageCopy` (803950),
  `RwImageApplyMask` (802af0) and `ImageStraightCopy` match. `RwRGBASetFromPixel` (803760) matches in Android's form (the
  pixel copied to a local), and `RwImageSetGamma` (803fe0) with rwplcore.h's `RwInt32FromRealMacro`.
- baresamp.c: `RwImageCreateResample` (80cd10) matches as it was, now that `RwImageCopy`'s name check passes.
  `ImageResampleGetAvgPixel` loses its `__forceinline`, which VC6 doesn't need.
- batextur.c: `TextureImageReadAndSize` (7f4690) matches, with `PalettizeImage` a static function as in Android (it was a
  macro for cl 13's sake).
- basync.c: `_rwFrameSyncDirty` (809550) matches with `FrameSyncHierarchyRecurseNoLTM`'s draft compiled in the matching
  build, as #1839 found, and `FrameSyncHierarchyRecurse` is `static` again, closing #495. `FrameSyncHierarchy` loses its
  `__forceinline`.

**Learned**
- RenderWare's float to int conversions are the SDK's macros, `int32fromreal`'s in-line `fistp`, not casts
  (docs/symptoms/2026-11-11-2342-renderware-float-to-int-is-int32fromreal.md).
- PC's `RwImageCopy` tests `ImageStraightCopy`'s result, which only shows where the helper is called rather than inlined
  (docs/symptoms/2026-11-11-2342-vc6-inlines-the-image-copy-helpers-by-itself.md).

**Left**
- `RwImageAllocatePixels` (8027a0): VC6 lays out the depth test's palette arm in line, the original after the returns
  (98 bytes; a switch, an inverted test and the arms set before it didn't move it).
- `ImagePathForAllFullNames` (8030c0): the same `lea` as under cl 13, where the original adds inside the memcpy.
- `ImageResampleGetSpan` (80ca20) and `RwImageResample` (80c600): x87 register choices; the latter is 0x40a bytes against
  0x420 with the SDK's macros.
- `FrameSyncHierarchyRecurseNoLTM` (809780): ebp and edi swapped, as under cl 13.
- `RwTexDictionaryFindNamedTexture` (7f39f0): the original tests the name's pointer and keeps the list's end in an
  argument slot; Android's `StringCompare` gives the same bytes as the draft. `TextureRasterDefaultBuildMipmaps`
  (7f5140): esi and edi swapped.
- `_rpUVAnimCreateConsistantMatrices` (7cbd80): VC6 inlines it into `UVAnimRead`, which the original doesn't.
