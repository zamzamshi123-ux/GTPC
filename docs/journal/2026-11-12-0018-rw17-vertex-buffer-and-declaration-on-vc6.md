# 2026-11-12: d3d9vertexdeclaration.c and d3d9vertexbuffer.c built with VC6 (rw17)

**Done**
- Took `d3d9vertexdeclaration.c` and `d3d9vertexbuffer.c` off `config/renderware-cl13.txt`. Each needed one helper written
  a little bigger so VC6's `/Ob2` keeps it out of line as the SDK's objects do: `_rpD3D9GetMinMaxValuesV2d` copies `min`
  and `max` member by member, as its V3d twin does, and `D3D9DynamicVertexBufferManagerCreate` passes
  `SizeDynamicVertexBufferManager[n]` as the size it just stored.
- Accepted four drafts written for cl 13 that VC6 matches unchanged: `_rpD3D9VertexDeclarationGetStride` (7522f0),
  `_rpD3D9FindFormatV3d` (755980), `_rwD3D9DynamicVertexBufferRelease` (7f5840), `_rwD3D9VertexBufferManagerClose` (7f5d20).

**Learned**
- VC6's inline choice is on the source-level size of the callee, a few statements either way, and it has no `/d2inlS` or
  `/d2inlT` to measure with: padding the body with repeated stores does
  ([symptom](../symptoms/2026-11-12-0018-vc6-inlines-a-helper-whose-body-is-a-few-statements-smaller.md)).
- VC6 inlines functions and statics defined after their caller, so definition order didn't explain either helper.
- The SDK's `rpworld.lib` and `rwcore.lib` members can be pulled out by their long names with a few lines of Python (the
  `ar` here doesn't take the `C:/daily/...` paths); their call relocations show which helpers are called out of line.

**Next**
- The six files left on the list: `baclump.c`, `d3d9device.c`, `baframe.c`, `rpskin.c`, `d3d9convrt.c`, `babinwor.c`.
  The same padding test tells whether a helper is a few statements from staying out of line, or whether only matching its
  draft caller will keep it.
