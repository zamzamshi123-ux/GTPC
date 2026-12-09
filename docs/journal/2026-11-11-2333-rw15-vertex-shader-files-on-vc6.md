# 2026-11-11: d3d9vertexshader.c and d3d9vertexshaderutils.c built with VC6

**Done**
- Took both files off `config/renderware-cl13.txt` (#1832). The frame pointer the original keeps came back once the
  matrices are `__declspec(align(16)) D3DXMATRIX`, as `d3dx9math.h` only aligns `D3DXMATRIXA16` for VC7 and later
  (`docs/symptoms/2026-11-11-2333-vc6-drops-d3dxmatrixa16s-alignment-and-its-frame.md`).
- Accepted three drafts that then match: `_rwD3D9VSGetWorldMultiplyTransposeMatrix` (764960),
  `_rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix` (764a70) and `_rwD3D9VSGetWorldNormalizedTransposeMatrix` (764c60).
  Their notes said cl 13 folds the one-bit identity test into `test` where the original has `and`/`cmp`: VC6 gives the
  original's code.

**Left**
- `d3d9vertexshader.c`'s four drafts and five of `d3d9vertexshaderutils.c` still differ under VC6.
- `d3d9device.c`: `D3D9ClearCacheShaders`, `D3D9ClearCacheMatrix` and `D3D9CalculateMaxMultisamplingLevels` are only
  called out of line by `D3D9System`, a draft that VC6 inlines all three into, where the original calls them for some of
  its cases. Until `D3D9System` matches, VC6 drops them.
