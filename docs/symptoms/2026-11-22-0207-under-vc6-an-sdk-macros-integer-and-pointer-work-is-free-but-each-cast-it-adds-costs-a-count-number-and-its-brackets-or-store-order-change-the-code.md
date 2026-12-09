# Under VC6 an SDK macro's integer and pointer work is free, but each cast it adds costs a count number, and its brackets or store order change the code

Family: calls

**Symptom:** our RenderWare C writes out what an RW 3.6 SDK macro does (`deps/rw36`'s rwcore.h, rwplcore.h, rpworld.h),
and putting the macro back changes VC6's code in some places but not in others.

**Try:** sort the macro by what it adds. rws (#3771) swept src/RenderWare against the SDK headers and measured each
site with whole-file try-func, then the gates:

- **Integer and pointer work is free.** These are brackets and casts round the same read or store:
  `RWPLUGINOFFSET`/`RWPLUGINOFFSETCONST` (rpanisot.c, rpskin.c, batextur.c's and bamateri.c's globals, d3d9rendst.c),
  `RwObjectGetType`/`RpGeometryGetFlags`/`RpWorldGetFlags` (bamesh.c), `rwObjectCopy` (baframe.c),
  `RwD3D9SetVertexShaderConstant`/`SetPixelShaderConstant`, `RwD3D9Draw*PrimitiveUP`, and `RWRGBALONG` after 8001e0
  all landed with the same bytes. `rwLLLinkInitialize` landed in p2core.c, where its store order is the original's.
- **Each explicit cast costs one count number** for the count-fragile functions after it. `RWRGBALONG`'s two
  `(RwUInt32)` casts in d3d9convrt.c's 8888/888 pixel packs come ahead of `_rwD3D9RasterSetFromImage` (8001e0), whose
  VC6 room is -31..+1. One cast keeps it and two break it, so those two packs stay written out with a note
  (d3d9convrt.c:144).
- **Brackets round float products, or another store order, change the code.** `RwV3dDotProduct(mw, mw)` brackets
  each product, and `_rwMatrixIdentityError` (7f1590) differs (bamatrix.c:171). `rwLLLinkInitialize` clears `prev`
  first, and `rxD3D9Instance` (756960) differs (D3D9pipe.c:237). `RwV3dAssign`'s structure copy makes 764d30 and
  764e70 differ. The SDK's `RtQuatNegate` negates the real part first and differs in 7c5ca0/7c60c0, so
  hanim/stdkey.c's own copy stays (stdkey.c:21-24). The bracketed products are
  [11-21-0652](2026-11-21-0652-vc6-a-real-cast-or-unary-plus-round-float-arithmetic-is-the-same-paren-node-as-a-bracket.md)'s
  paren nodes.

Plain field reads where the SDK has a getter macro (about 1700 sites, `geometry->numVertices` and the like) stay as
they are. The macro would only add brackets round the same read, and nothing shows which form the original wrote in
the SDK's own code. rws also removed re-declarations that the SDK headers already have: rwstring.h's six, three in
baframe.h, and bastream.c's `rwSTREAMSTACKSIZE`.
