# A `.cpp` written in the exe's emitted order makes cl 13 hold other functions than the original, so put its definitions in libGTASA's DWARF order

Family: calls

**Symptom:** every own function of a unit is in place (own out of place unchanged), but some of its inline copies sit
on the other side of an own function than in the original, and the bytes after them are off. Entity.obj on
87a1aff91: CEntity::SetModelIndexNoCreate came out at 5334e0, ahead of CSimpleTransform's constructor,
CPlaceable::TransformIntoWorldSpace's two copies and the CPtrListSingleLink/DoubleLink Add/Remove copies; the
original has those copies at 5334e0-5336b0 and SetModelIndexNoCreate after them, at 533700. Main's Entity.cpp was in
the exe's address order (config/functions.csv from 532a90 on), which earlier order passes chose to get the own order
right (ord1-ord11, #3765 ... #4146, and others; aud110 read each one's log).

**Try:** write the unit's definitions in libGTASA's DWARF `decl_line` order (zsrv's hld, #4266; audited by aud110,
#3750 7222842311). The exe's order is cl 13's *emission* order: pass 1's functions in definition order, then the held
ones (a function defined ahead of a callee waits for a later pass,
[11-27-1301](2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md)).
A `.cpp` written in that order defines every held function after its callees, so nothing is held: the own order
comes out the same, but the copies the original wrote ahead of its held functions now come after them. libGTASA's
`.cpp` is the original's source, so its definition lines bring back the original's holds:

```cpp
// Entity.cpp after #4266, libGTASA's order: SetModelIndexNoCreate (libGTASA's Entity.cpp:220) is defined
// ahead of HasPreRenderEffects (libGTASA's :943), which it calls, so it waits a pass, as in the original
void CEntity::SetModelIndexNoCreate(uint32 index)      // Entity.cpp:133
{
    ...
    m_nFlags.bHasPreRenderEffects = HasPreRenderEffects();   // Entity.cpp:139
}
...
bool CEntity::HasPreRenderEffects()                     // Entity.cpp:582 (the exe has it first, at 532b70)
```

hld's `dwo.py` (zsrv's scratch `fm/hld/kit`) keeps the longest run already in DWARF order and moves each other
definition to the slot after the kept function with the greatest DWARF line below its own; free and static functions
and overloads are matched by parameter types. 136 definitions moved in 11 units (Entity, Collision, cheat, Ped,
Population, Sprite, fluff, font, Automobile, Bmx, Trailer), whole definitions only: aud110 checked the item multisets,
`#if` contexts, the non-function items' order and the file-scope data (same symbols, offsets and guards).

| main → #4266 | 87a1aff91 (hld) | e4982f36a (aud110) |
|-|-|-|
| copies out of order (seq3) | 588 → 576 | 569 → 557 |
| own functions out of place | 18 = 18 | 18 = 18 |
| `.text` in place | 0x3dab71 (92.48%) → 0x3eba96 (94.06%) | 0x3db096 (92.51%) → 0x3ebfbb (94.09%) |
| `.text` objects at the original's address | 747 → 749 | 747 → 749 |
| pairreg | 10 fixed, 0 reversed | the same |

Every one of the 11 objects got better and none worse; per object, items at the original's address went Ped
107 → 153 of 200, Automobile 89 → 122 of 152, Collision 73 → 98 of 131, Population 78 → 86 of 86 (aud110).
SetModelIndexNoCreate is at 533700, PlaceCouple's copy at 613d60 and CanBeDeleted at 5df100, the original's. No
count-fragile function is in these units, and cwprobe's maps were identical before and after. One DWARF descent was
kept: Ped.cpp defines SetAimFlag(CEntity *) (:1149) ahead of SetAimFlag(float) (:1159), against libGTASA's :2095 and
:2075, and both are at the original's addresses (5deed0, and 5e8830 held).

Where DWARF order didn't help, the hold isn't `.cpp` order: hld dropped 17 units with no gain, Placeable (3 → 2, but
it reverses FreeStaticMatrix and `CMatrix(float)`), QuadTree (InSector at libGTASA's :355 holds GetAllMatching and
ForAllMatching, 2 → 4), and Physical, FileLoader_overlay and handy (their DWARF order needs file-scope constants moved).
AESoundManager's 16 are precompiled copies placed by the `.pch` offset, Pad's 7 are nine CPad accessors that are
in-class inlines in libGTASA's Pad.h:508-540 and out of line on PC (Pad.cpp:51 on, #1614), and AudioEngine's 5 are
user-declared in-class constructors (header placement). The maintainer's hld
([its entry](../journal/2026-11-27-1525-hld-the-copies-that-cross-own-functions-are-functions-the-original-held-at-libgtasas-places.md),
#4263) found the same cause in Vehicle, Object, setpieces, fxEmitter, TexturePool and BugstarInterface.
