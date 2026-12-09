# A float that's only copied adds no scheduler node, named or bracketed

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a draft whose only region is capped at 82 nodes with no `#615` pseudo-instructions in it (only copies of
floats into a vertex buffer, as integer moves), and the first instructions' priorities are off by a little, as if the
region's end were elsewhere. `CSprite::Set4Vertices2D` (70e1c0), 54 bytes.

**Try:** don't count on #2148's single-use named float or a bracket pair to move the break here: a named float for
each of 1 to 4 screen coordinates, or `(Rectangle.right)` round the macro argument, gave the same 54 bytes in every
case. Those nodes come from float arithmetic; a value that's only copied is moved with integer instructions and leaves
none. Such a region's break moves only with the instructions themselves.
