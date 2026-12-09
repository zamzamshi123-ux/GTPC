# 2026-11-12: RwD3D9RasterStreamReadDDS drafted (dc5)

**Done**
- `RwD3D9RasterStreamReadDDS` (sub_81f360, 5808 bytes), the last of the five large D3D9 driver functions that were
  only asm, is a draft in d3d9dxttex.c, between the DXT decompressors and `RwD3D9DDSTextureRead` as in the SDK
  object. It reads the DDS magic and header (the DirectX samples' dds.h layout, whose `DDSPF_*` pixel formats the SDK
  object defines), maps the pixel format to a D3D format with `_rwD3D9CheckValidTextureFormat` and
  `_rwD3D9CheckValidCubeTextureFormat`, creates the raster (a cube texture through the device for cube maps), reads
  or skips each level of each face, works out the raster's alpha, depth and format (a DXT1 texture has alpha if a
  three-colour block has a transparent texel), and otherwise falls back to reading the pixels into an image (the
  DXT1/3/5 decompressors or a per-format loop) and setting the raster from it.
- The draft is 0x169f bytes against 0x16b0, with 1779 instructions each and 98.8% of them the same in the same order.
  What's left is a rotation of esi, edi and ebp in the first half and a few spots (the comment above it).

**Learned**
- The SDK object's `RwD3D9RasterStreamReadDDS` (0x19f0 bytes) isn't the game's: Rockstar took out palettised textures,
  the luminance conversions and `_rwD3D9ImageFindFormat` in the fallback, and added A2R10G10B10, A2B10G10R10 and
  A16B16G16R16. The rest is the same code, so the SDK's disassembly (mnemonic diff against the asm) was the map.
- VC6's register and slot choices didn't move with declarations, names or extra declarations ahead of the function,
  only with the code (the new symptom file).

**Next**
- The register rotation: something in the first half (FOURCC path, common level loop) still differs in weight from
  the original. A natural form for the pitch path's `size` that ends in the FOURCC path's `imul esi, ebp`.
