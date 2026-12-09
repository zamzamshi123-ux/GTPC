# fluff's and WeaponInfo's first records sit below the .pch's 0x438 reserve, so no .pch that holds CVector() or CMatrix() keeps them in pass 1

Family: tools

**Symptom:** a body that the original writes in pass 1 is held to the end in ours by the `.pch` offset rule
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
and no change to the `.pch`'s contents or order can free it. hld5 found two (#3750
[7238726871](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238726871)):

- fluff.obj's CEscalator(), the unit's first record, at `ex` offset 0x18. It inlines CVector() (our `.pch` 0x33fe) and
  CMatrix() (0x48c3), a gap of 18,603 bytes;
- WeaponInfo.obj's CWeaponInfo(), the first record at 0x1a. It inlines CVector(), a gap of 13,284 bytes.

**Try:** turn the original's pass-1 bodies into bounds on its `.pch` (hld5's `fm/hld5/kit/bounds.py`). If a body
that inlines precompiled body p is in the original's pass 1, the original's offset of p was at most that body's own
offset. Our `ex` offsets stand in for the original's, which are unknown. Where the bound is below our `.pch` offset:

| precompiled body | bound | ours | from |
|-|-|-|-|
| CVector() | ≤ 0x18 | 0x33fe | fluff's CEscalator() (WeaponInfo's 0x1a) |
| CMatrix() | ≤ 0x18 | 0x48c3 | fluff's CEscalator() |
| CVector(float, float, float) | ≤ 0xd6b | 0x345d | Physical's CColPoint::SetNormal |
| CMaths::Min | ≤ 0x1550 | 0x31b5 | Timer's UpdateVariables |
| CMatrix::GetTranslate | ≤ 0x1bd0 | 0x4cf9 | IplStore |
| CRect(float, float, float, float) | ≤ 0x7ce8 | 0xb6dc | font's PrintChar |
| CRect::DoesIntersect | ≤ 0x11e0 | 0xc210 | QuadTree's InSector |
| CAnimBlendHierarchy::GetHashKey | ≤ 0x7f65 | 0x880d | AnimManager's GetAnimation |

A `/Yc` compile starts its `ex` with the 0x438-byte reserve record, and the header's bodies follow it, so no precompiled
body can sit below 0x438. 0x18 and 0x1a are below that. So, on this model, the original has one of these:

- fluff.cpp and WeaponInfo.cpp weren't compiled `/Yu`, which is what build.py's NO_PCH_UNITS does for 17 units today;
- or the original's headers brought kilobytes of IL in ahead of those first records, which ours don't;
- or the original's `.pch` didn't hold Vector.h's and matrix.h's bodies.

font.cpp's `.bss` proves it was `/Yu` (pchm2), so its CRect bound rules out the first for font (hld5 reads it as the
second). cheat.obj points the same way. The
original writes CSimpleTransform's SetHeading and CMatrix's Translate ahead of Timer.h's GetTimeScale (`.pch` 0x886).
Under the merge, that needs CSimpleTransform's and Translate's IL below 0x886. Ours has CSimpleTransform's at 26,589
in the unit and Translate at 21,687 in the `.pch`. It fits a `.pch` without matrix.h.

This is evidence for the maintainer's open `.pch` decision, not a conclusion. That decision covers pcho's options C1
and C2
([pcho's entry](../journal/2026-11-28-0414-pcho-the-precompiled-headers-options-each-built-and-measured-for-the-maintainers-decision.md))
and uil2's two `.pch` places (#3751
[7234977243](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7234977243)). The bounds assume our
`ex` offsets equal the original's, and they come from hld5's model, which misses vtable-only virtual bodies
([the predictor file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md)).
None of the eight rows has a backed include move. Adding fluff.cpp or WeaponInfo.cpp to NO_PCH_UNITS is a tools/ change
for the maintainer, and wasn't built.
