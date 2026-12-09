# 2026-11-19: dat5, RenderWare's `.bss` placed by VC6's hash (#2746)

**Done:** VC6's C1 orders a file's `.bss` by a hash of the names, now worked out (symptom 2026-11-19-2241), and 21
RenderWare files' sections are defined so that it gives the original's, and placed by `data-rows.py bss`. 0x446c bytes
and 13 asm files went (data-coverage.py: asm/'s `.bss` was 0xe83d3 bytes in 108 files on 95b07ad32, now 0xe3f67 in 95).
- **The hash.** C1.DLL's name table hashes `h = h * 4 + (h >> 4) + c` over the name's bytes as unsigned, from 0,
  and keeps `(h >> 16 ^ h) & 0xffff`. The file scope's table has 1,024 buckets, by that value `& 0x3ff`, the one defined
  last first in a bucket. A function's static goes by its decorated name. The walk is cl 13's: the plain statics
  as it goes, the ones with an initialiser after it in definition order. It gave the order of all of 1,100 test names
  (dat3's r5 and r7 files and 300 random ones of 5 to 31 characters).
- **What the sections needed.** Each section is its plain statics in bucket order, then a run in definition order,
  so what comes after the first fall in bucket order has an initialiser (`= 0`, `= NULL`, `= {0}`), as rpworld.lib's
  `d3d9vertexshader.obj` has too. Each such definition says so in a comment. Besides that:
  - globals the build only declared are defined where the original has them, as externs or as commons before:
    baclump.c's free lists and `clumpModule`, bamateri.c's four, batextur.c's free lists and `dummyTexDict` (static,
    as the SDK's objects have them), d3d9device.c's `WindowHandle`, `_RwDirect3DObject`, `_RwD3DAdapterIndex`,
    `_RwD3DDevice`, the two surfaces, `_RwD3D9ActiveViewProjTransform` and the four `_rwD3D9CPUSupports*`,
    d3d9vertexshader.c's six, d3d9vertexshaderutils.c's `D3D9ViewProjTransform`, nodeD3D9SubmitNoLight.c's
    `_rwD3D9ImmPool`, badevice.c's `RwEngineInstance`, skind3d9.c's `_rpSkinGlobals` and baworobj.c's four extension
    offsets;
  - batkreg.c's `toolkitNonFLRegList` and `numRegToolkits` swapped, in the order of Android's batkreg.h;
  - bamateri.c's rights statics ahead of `materialModule`.
- **Rows.** Placed sections that are now part of bigger ones were turned back into asm and placed again with them:
  d3d9vertexshader.c's `TextArray` (c93af8), batextur.c's `textureModule` (c97b4c), skind3d9.c's shader constants
  (c970a0), d3d9vertexshaderutils.c's transforms (c94c70). baworobj.c's row grew to the end of its section (80 to 96
  bytes). osw.cpp's `bWindowResized` row gives up the 4 bytes of fill at c92470 that are rpanisot.c's `anisotModule`.
- **bss-order.py** models it for RenderWare's files: it compiles them with VC6 and works the values out
  (`vc6_value`), and `--hash --vc6` prints a name's.

**Left:**
- rpmatfx.c and rpuvanim.c have drafts, so data-rows.py doesn't place their sections (c9ab50, c978f8). rpmatfx.c's
  is the original's once `MatFXInfo` has an initialiser.
- c9b0a8 to the end of `.bss` is the commons (`_rxD3D9VertexShaderConstants`, `meshModule`, `RwD3D9AdapterInformation`
  and the rest, with the CRT's): the linker's, in no file's section.

**Gates:** see the pull request.
