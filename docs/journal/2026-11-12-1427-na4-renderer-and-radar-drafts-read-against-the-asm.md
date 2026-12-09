# 2026-11-12: Renderer and radar drafts read against the asm (na4)

**Done:**
- `CShadowCamera::MakeGradientRaster` (705d20, #298) matches. PC's isn't Android's: the two colours are function statics
  in `.data` (8d5218 = 128, 8d521c = 64), the step is `(float)(endColor - startColor) / Height` added per line, the loop
  runs `y < Height`, the right end is `Width - 1` and the test is `Height < 1`.
- `CRadar::ClipRadarPoly` (585040, #184) matches, from 372 bytes: `prevClip = beforeClip;` before `num++;`, and the
  corners copied with `pClipVerts[num++]`. The draft's `__declspec(align(8))` on `radarCorners` isn't needed.
- `CWorldScan::ScanWorld` (72cae0, #314) stays a draft, 2284 to 1764 bytes: the first loop decrements `NumPoints` after
  shifting the points down (`C3 < NumPoints - 1`), and its first 0x170 bytes match.

**Learned:** three symptom files (2026-11-12-1427-*). Drafts that sweeps have passed over many times can still be off
by a statement whose order or placement the asm shows directly: an in-place `inc [mem]`, a bound register decremented
alongside its count, a constant read from `.data`.

**Left:** ScanWorld's two do-while tests, which the original works out branch-free (`neg`/`sbb`/`inc`, `setl`, `test`)
where cl 13 branches, and its slots. Its draft comment lists what was tried.
