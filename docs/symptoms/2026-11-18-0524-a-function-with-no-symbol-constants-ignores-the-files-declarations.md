# A function whose constants line has no symbol can't be moved by the file's declarations

Family: tools

**Symptom:** a RenderWare draft is off only in register colouring, and the SDK object holds the exe's bytes, so the
original translation unit's declarations look like the lever: what it declares ahead of the function, and in what
order. In bameshop.c, TriStripStripTris (759790) stayed at 88 / 36 (`rank-drafts.py`, plain and masked) for 0 to 63
`extern int` pads ahead of the file, 40 extern variables and functions, 20 static functions defined ahead of it, the
prototype list removed, the SDK's `rcsid` added and `/Zl`. The logging VC6's `constants TriStripStripTris` block lists
only value constants (`kind=7`: 0, 1, 2, 3, 4, 12, 0x10502 and 0x30502), every one referenced, and no symbol
(`kind=3` or 4). Only a symbol's temporary has a key that a declaration count moves, and only a `refs=0` one changes
anything when it is let go.

**Try:** read the function's `constants` block from `tools/logging-cl.py` first. With no symbol in it, no pad, include
order or prototype list can change the function, so skip the declaration sweeps. To see whether the file declares what
the original did, compare our object's COFF symbol table with the SDK object's, entry by entry: the data symbols and
function statics, the function order and storage classes, the externals in the order they are first referenced, and the
`__real` constants. For bameshop.c they were the same but for the SDK's `_rcsid`, and the SDK object has no
`.drectve` because it was built with `/Zl`. Its compile record (`.debug$S`, S_COMPILE) was byte for byte ours.
