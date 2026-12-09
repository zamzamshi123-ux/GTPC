# An unused local's scope is the lexical block whose address range holds its line's rows

Family: locals

**Symptom:** a DWARF local with no location sits in a `DW_TAG_lexical_block`, and Android's text puts it in a bare
`{ ... }` block or at another level, so where to declare it in our text isn't clear: the local has no code of its own,
so its own entries can't place it.

**Try:** list the rows whose addresses fall inside that block's `low_pc`/`high_pc` range (nol2's `fm/nol2/kit/blk.py
ADDR NAME` prints the lines inside and outside it, and the block's other locals). The lowest line inside is where the
block starts, and our text should open the matching block there. `CWorld::FindObjectsKindaCollidingSectorList`
(565000, World.cpp; nol2 #3592): `float Temp` (2918) has no location, and line 2918 holds an inlined GetBoundRadius
record whose read is shared with the next line's. Android's text has a bare block round `float Temp;` and the
distance test, but the block holding Temp starts at 2907, the scan-code `if`'s body. So Temp went into that body:

```cpp
if (pEntity11->GetScanCode() != GetCurrentScanCode())
{
    pEntity11->SetScanCode(GetCurrentScanCode());
    ...
    float Temp = pEntity11->GetBoundRadius();
    if (Distance < pEntity11->GetBoundRadius() + Range)
```

cl gave the same bytes. Outside Camera.cpp, all 14 of nol2's no-location locals placed by their declaration line's
evidence were free; in Camera.cpp an unused local can move other functions
([11-20-1321](2026-11-20-1321-unused-plain-locals-are-byte-neutral-except-in-camera-cpp-where-a-declaration-moves-other-functions.md),
crJ's [11-20-1313](2026-11-20-1313-an-unused-local-moves-a-later-functions-bytes-through-a-key-its-file-declares-after-it.md)).
