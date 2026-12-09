# A declaration's symbols are one plus its parameters, named or not, a redeclaration pays again, and KeyFramesInBlock's +1 fits anywhere ahead of weather.h

Family: locals

**Symptom:** you're looking for a count payment of exactly +1 (or checking what a header edit costs), and you reach
for parameter names, forward declarations or a second declaration of something the headers already have.

**What each costs** (`il-dump.py src/Game/Peds/PedGroup.cpp --grep ...` on main 92b22fce0, CTaskComplexSequence's
constructor as the unit's last key, every edit in the precompiled header):
- `bool KeyFramesInBlock();` taken out of AnimBlendSequence.h: -1 (47937 to 47936), as hd50 said.
- A function declaration costs 1 plus 1 per parameter. Parameter names cost nothing: `Eq(const CVector &v, const float f)`,
  `FromDivide(...)` and `operator*=(const CVector &v)` with Android's unnamed parameters (the DWARF's too) change no
  number, and `CVector Multiply3x3(const CMatrix &m, const CVector &v);` costs 3 named or unnamed.
- A redeclaration pays again: that Multiply3x3 in Vector.h (Android's place), with matrix.h's declaration kept, moves
  the end of the unit by 3, not 0.
- A forward declaration of a class that's already declared costs nothing (`class CVector; struct CompressedQuat;` in
  CompressedFloat.h, as Android and the DWARF have them).
- `friend class CPed;` (Android's, in CAnimBlendSequence) costs +1 where it is and -1 where CPed is first declared, so
  the unit's end doesn't move: the friend declares CPed early, it doesn't add a symbol.
- The DWARF's anonymous enum of AnimBlendSequence.h:13 (five ABS_FLAG_ names) in place of the defines: +6.
- CLightFxs (its three data members only) moved from specialfx.cpp to specialfx.h, its DWARF home: +13 in every unit.

**Where the +1 for KeyFramesInBlock can go:** with the declaration removed, one scratch `extern int` after each
include of src/Game/precompiled.h, and try-func on every count-fragile unit: after Timer.h, Clock.h, FileMgr.h,
Draw.h, TxdStore.h, Streaming.h, AnimManager.h, CutsceneMgr.h, Renderer.h, specialfx.h and pointlights.h every fragile
function matches; after weather.h, PC_PlantsMgr.h, CustomCarEnvMapPipeline.h and shopping.h 4e6f60 differs (weather.h
brings in the audio headers, docs/symptoms/2026-11-23-0640-*). The removal alone breaks 4e6f60 and 55a780. So the
payment needn't sit next to AnimBlendSequence.h: any +1 ahead of weather.h in the precompiled header does it.

**Try:** a +1 has to be a parameterless declaration (or an extern, an enum constant, a data member) that's new to the
unit. Renaming or unnaming parameters, forward declarations, friends and moving a declaration pay nothing; a second
declaration of the same function pays its full cost but is a duplicate neither source has.

**Update (fsf, 2026-11-27):** moving an in-class inline's body to after its class isn't one of the free moves: the
definition is priced as a redeclaration, 1 plus its parameters
([11-24-2250](2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md)).
