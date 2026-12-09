# 2026-11-18: fm-2712, forms that might escape 6e91d0's four Start*Waves locals without code

Notes only, for #2712. `CWaterLevel::RenderHighDetailWaterRectangle_OneLayer` (6e91d0) still matches through the
`if (0)` stand-in, and the code is unchanged.

**Done**
- The original's copies (`mov eax, [P1+x]; mov [slot], eax`) sit at the declarations, interleaved with the delta
  computations, and no second store to those slots appears. So a second definition can't explain them. Only an escape
  can, as #2623 found.
- Each variant replaced the stand-in block. Results from `try-func.py ... 6e91d0`:

| variant | result |
|---|---|
| no block (baseline) | 1365 bytes differ, frame 0xb4 |
| unused local array `const float *WavePtrs[4] = { &StartBigWaves_1, ... }` | 1365, 0xb4 |
| `(void)sizeof(EscapeWaveLocals(&...))`, an unevaluated call | 1365, 0xb4 |
| `(void)&StartBigWaves_1;` and the other three | 1365, 0xb4 |
| the triangle sibling's shape: the four declared uninitialised at the top, then assigned | 1365, 0xb4 |
| `*&StartBigWaves_1` (and the others) in the loop's reads | 1365, 0xb4 |
| used pointer locals `const float *pStartBigWaves_1 = &StartBigWaves_1;`, read as `*p...` in the loop | 1365, 0xb4 |
| `bool bDebugWaves = false; if (bDebugWaves) EscapeWaveLocals(&...);` | **matches** |
| zero-trip loop `for (Int32 i = 0; i < 0; i++) EscapeWaveLocals(&...);` | **matches** |
| the current `if (0)` block | matches |

**Learned**
- The escape needs the address to reach a call (or a store to memory) that is still in the IL when the prescan runs.
  An address that only goes into a local pointer is forwarded before the prescan sees it: the unused array, the used
  pointer locals and `*&` give no escape. So do `sizeof` and a bare `(void)&`.
- Any dead block the prescan still sees works: `if (0)`, a local `false` flag, or a zero-trip loop. They give the same
  bytes. The original's text is presumably one of these, for example a debug block under a local flag, which is R*'s
  usual way to switch one off. But what it called and with what is unknown, and Android's text and libGTASA's DWARF
  have no row for it (3495 to 3573). The local-flag form is no less invented than `if (0)`, so the tag stays.

**Next**
- #2712 stays open. Closing it needs the original's text for libGTASA's rowless lines 3496-3572. Without that, a
  plain form would have to make cl 13 keep the four copies, and none of the forms above does.
