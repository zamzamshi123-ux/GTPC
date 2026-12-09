# Unused CVectors number a function's reference temporaries two later each

Family: floats

**Symptom:** you add an unused DWARF local. Three unused floats leave the function's bytes alone, but one or two
CVectors turn a product's operands. In CCam::LookBehind (520690), the DWARF's `CVector TestTarget;` and `CVector
TempSource;` (1466/1468, after the ped arm's Normalise) make line 8412's `Source.z -= DotProduct(((CPed
*)CamTargetEntity)->m_vecGroundNormal, Source);` load its x term the other way round, `fld [esi]; fmul [eax]` for `fld
[eax]; fmul [esi]` (+541, 2 bytes). That line comes BEFORE the declarations. scaleOfCollision, zColModSrc and zColModDst
from the same arm are neutral.

From a logging compile of each, the two CVectors move every front-end `$T` of the function by 2 in C1's numbers
($T138068 to $T138070, from the function's first line on). So C1 numbers a function's temporaries after its whole body,
not where they appear. In C2's numbering they move by 4: each CVector's inline constructor costs 2, and an unused float
costs 0 (crA's costs). The DotProduct's two reference temporaries go from #662 and #659 to #666 and #663. Their commute
ranks are n mod 8 times 32 (`1.c008`/`1.6008` to `1.4008`/`1.e008`), so the higher-ranked operand changes sides. For
that term the order holds while the C2 shift mod 8 is 0, 1, 5, 6 or 7, and it turns at 2, 3 and 4.

**Try:** a function-local order like this is paid only inside the function. Keep the shift in the holding residues with
other backed declarations or uses in it. An unused static or a scalar costs C2 nothing, so it can't pay. LookBehind's
DWARF-backed static arrays gLookBackZModColModSource/Target are neutral, and its only backed C2-numbered candidates are
initialisers: Android's `zColModSrc = gLookBackZModColModSource[idx]`, which an empty location list contradicts, and the
located `DistanceInFront` (=0.25, =2.3). Neither form is settled, so TestTarget and TempSource stay out (crJ). Before
adding a class-typed local, run try-func on the function itself as well as on the file.
