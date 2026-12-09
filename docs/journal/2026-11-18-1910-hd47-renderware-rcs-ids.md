# 2026-11-18: hd47, RenderWare's RCS ids (#2746)

**Done:** 68 files of src/RenderWare have their RCS id (`static const char rcsid[]`, the exe's bytes,
after their includes, as hd31's bameshop.c), and `data-rows.py rdata` placed 63 sections in 21 runs, 0x1184 bytes of
`asm/rdata` (its text 260,644 bytes to 233,561). 22 found sections stay asm, as no name finds them in every build (a
source with drafts).

**Learned:**
- The 90 `@(#)$Id` strings in `.rdata` from 874c18 name 89 files of src/RenderWare (stdkey.c four times: hanim's #1,
  and three of a `dev` #27). Five had their id already (baclump.c, bameshop.c, d3d9vertexshader.c, d3d9rendst.c,
  d3d9dxttex.c).
- Thirteen files already have a row of config/data/ for their `.rdata` (D3D9pipe.c's `__RwD3D9PrimConvTable` and the
  like), which starts after where the id would be: an id in the file makes its `.rdata` longer than the row and stops
  the build, so those keep their rows, and their ids wait for the rows to be moved to the id's address.

**Next:** the thirteen with rows; the three `dev` stdkey.c ids (which files they're the copies of).
