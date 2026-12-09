# A struct local is a colouring range only when it's read whole by an integer copy

Family: locals

**Symptom:** a priority sum counts the ranges of every block a range lives through, and a struct local's pieces
count in some blocks but not in others. In 6513a0, vecOffset's three pieces are ranges in the matNew block, while
rwQuatSlerp (an RtQuat written by `*(qpResult) = *(qpFrom)` in the slerp macro's copy arms) names no range in any of
the macro's blocks.

**What it is** (cl 13 at the game's flags, the logging cl's `node class=0` lines, hd52):
```cpp
V3 s;                                      // never address-taken
if (t <= 0) s = *a; else if (t >= 1) s = *b; else { s.x = a->x * t; s.y = a->y * t; s.z = b->z * t; }
g = s.x + s.y * s.z;                       // read as floats: s is one memory object, no range
*gv = s;                                   // read whole: three `_s$` class-0 ranges (four for an RtQuat)
```
The same holds for CVector, RwV3d and RtQuat. Writing a struct with integer moves (a struct copy into it) isn't
enough; it has to be read by one. An address passed to a call (the quaternions given to RtQuatConvertFromMatrix, the
slerp cache, the matrices) keeps it out too. Source-level integer field copies (`*(RwInt32 *)&q.x = *(RwInt32 *)&p.x`)
add no range either: they're memory-to-memory moves, and their temporary register is picked after colouring.

**Try:** to see whether a block can gain a range without changing code, check the frame log (`frame var ... kind=4`)
and the first colouring's nodes for the local. If it isn't a node, nothing in that block names it.

A related lever (hd52, 6513a0): a range's priority loses every range of a block it lives through without being
referred to there. So a block boundary between a constant's two uses and a run of other ranges lowers the
constant's priority a lot (the exception state 4: 13 to -2 with a test that splits the tail before the state stores).
None of the empty constructs tried (`if (p) {}`, `do {} while (0)`, `switch (0)`, a goto to the next line, a scope,
`return`) survives to colouring as a block.
