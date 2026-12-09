# One local of ours in two of the original's slots is two variables; two of ours in one slot can be one

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft with the original's instructions and frame size, and only `[esp + N]` offsets differing, in a
function with two similar loop nests. `CPointLights::RenderFogEffect` (7002d0) was 76 bytes off that way; declaration
order and a parentheses search had moved nothing.

**Try:** `tools/frame-model.py original LISTING PROC DIFF` gives each of our locals' offsets in the original, and two
shapes in that table name the source change without any packing by hand:

- **one local, two offsets** (`_X$ original {-188: 4, -180: 4}`, and the same for `Y` and `Index`): the original has
  two variables where we have one. Here the directional light's loops and the point light's each have their own `X`,
  `Y` and `Index` (`for (Int32 X = ...)` in each nest), where the draft, like Android, declared them once at the top:
  76 bytes to 46.
- **two locals of ours at one offset in the original, with nothing else moved into it** (`_DiffX$ {-184: 4}` and
  `_DiffX2$ {-184: 4}`; `_DiffY$` and `_DiffY2$` both at -172): the original has one variable assigned twice. The
  second differences are stored in `DiffX` and `DiffY` again, which matched. Either pair alone doesn't (46 and 42
  bytes), and before the loops' variables were split the same change had made the frame 4 bytes smaller, so do the
  split first.

The second dot product in a variable of its own (Android's `DotP2`), and the terms of that product and of `LenSq` in
all six orders, change nothing: cl gives the same references whatever order a sum is written in.
