# 2026-11-22: #3751 (inl2) three functions back in the original's objects, 155 fewer COMDATs from another object

**Done:** CAEGlobalWeaponAudioEntity's constructor and destructor are inline in its header, as Android's are, so their
copies are AudioEngine.cpp's (506c50, 5075b0) and so are the three vtables they bring (rows moved to AudioEngine.csv).
CVehicle::GetHeightAboveRoad is an inline definition in Vehicle.cpp (Android's is inline in Vehicle.h, which has no
CModelInfo here) rather than boat.cpp's out-of-line one, so Vehicle.cpp's vtable emits it as the original's does
(6d63f0). FxPrimBP_c::Load moved from fxPrim.cpp to fxLoad.cpp, where Android has it. The original has it among
fxLoad.cpp's code and its constant and string among fxLoad.cpp's .rdata. `tools/reorder.py` (#3778) then put fxLoad.cpp's
functions back in order. `link7.py --compare`: 1,379 COMDATs from another object to 1,224. No byte changed; every gate
passed.

**Learned:** most of #3751's count is a handful of functions defined in another file, each of which stretches its
object's span over its neighbours. Most were put out of line so that ld would place a copy where the original has it,
which is the wrong object for LINK
([symptom](../symptoms/2026-11-22-0500-most-comdats-from-another-object-are-a-few-functions-defined-in-another-file.md)).

**Left:**
- CTaskComplexLeaveCarAndDie's three, which are 765 of the count on their own: inline as Android's, they keep their
  bytes but flip Camera.cpp's 51a740, which then matches only at shifts -16 to -5. That needs a backed payment.
- CPad::UserTrackSkipButtonJustPressed: PC only, and Pad.h reaches six fragile units.
- clouds.cpp's two (CustomCarEnvMapPipeline.cpp's in the original): our stand-in D3DLIGHT9 there types Direction as
  D3DVECTOR, so RenderHorizon doesn't compile as it is.
- CPools::Save/Load (Android has them in savegame_overlay.cpp, as we do) and the bank loaders' interleaving: nothing
  says otherwise.
