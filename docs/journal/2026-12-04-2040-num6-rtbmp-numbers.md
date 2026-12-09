# 2026-12-04: (num6) rtbmp.c's header offsets named (#4452)

num5's list had six RenderWare files (bameshop.c, rtbmp.c, cpuext.c, bacamera.c, linear.c, palquant.c) as explained
by #4987's journal but not in the code. They are explained in the code: #4987 put a block comment in each (the
tri-stripper's numbers, the BMP format's, cpuid's leaves and the Windows versions, the frustum's corner and plane
indices, the uv key's affine layout, the quantiser's four channels). `tools/bare-literals.py` only counts a literal
as `commented` when a comment is on its own line, so those files' counts didn't move.

## Done

- rtbmp.c: the headers' field offsets in caClutBuffer named (`BMPFILEOFFBITSOFFSET`, `BMPFILEHEADSIZEOFFSET`,
  `BMPHEADSIZEFIELDSIZE`, `BMPINFO*OFFSET`, `BMPCORE*OFFSET`; invented, marked "real name unknown"), and the block
  comment no longer lists them.
- The other five files' literals are what their block comments describe (triangle and bitset arithmetic, cpuid
  registers and leaves in the ports' `#else` branches, frustum and uv indices, channel indices), so they're left as
  they are.

## Decided

- `#define`s only, no new includes. Same bytes.

`tools/bare-literals.py --per-file`: rtbmp.c 91 → 83.
