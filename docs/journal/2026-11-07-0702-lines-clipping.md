# 2026-11-07: CLines::RenderLineWithClipping, more tries

**Done:** another pass at `CLines::RenderLineWithClipping` (#295), the draft #827 left. It still differs in the same 23
bytes at the end of its loop, where the original steps the vertex pointer (`add esi, 0x48; dec edi`) before storing the
second vertex's y. `Lines.cpp` now takes `VertexBuffer` and `TempVertexBuffer` from `Sprite.h` instead of its own copy.

**Learned:** none of these changes moves those 23 bytes:

- `try-func.py --flags` with `/G6`, `/G7` or `/GB`. `/G5` is worse, at 0x2ac bytes.
- `2 * Segment` indices, `++Segment`, a `while` loop, `(float)Segment / NumSegments`, and `TempVertexBuffer` declared as a
  plain `RwIm3DVertex` array.

These are worse: a pointer to the segment's vertex pair, a `Verts` pointer to the buffer (41 bytes each), `(Segment + 1.0f)`
(0x2af bytes), `UInt16 Segment` (0x2c2), and the second vertex's position set before its colour.

**Next:** the draft stays as it is. The difference is in how `cl` schedules the loop's last block, not in anything the
variants above change.
