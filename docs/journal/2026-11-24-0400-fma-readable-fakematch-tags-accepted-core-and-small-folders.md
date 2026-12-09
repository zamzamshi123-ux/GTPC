# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Core and the small folders (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for
`src/Game/Core` and the folders with a few tags each (Maths, SaveLoad, ModelInfo, Event, Animation, Interiors,
Ragdoll, Objects, Effects), comments only.

Accepted (39 sites): Camera.cpp's early returns, written-out operator+= and SetCamDirectlyBehind, other object
expression, initialiser, written-out DEGTORAD, IsWeaponFlagSet calls (#2625), local types, literals and the movie
tool's named strings (#3818, #2524, #3324, #2216, #3901, #4010); Fire.cpp's written-out dot product (#3473);
Init_overlay.cpp's Int16 (#3324); Physical.cpp's product orders (#2504); Ropes.cpp's written-out DotProduct (#454);
Stats.cpp's return (#3818); Wanted.cpp's local (#3489); World.cpp's early return, declaration place and the four DiCo
lines' second bracket pair (#3818, #2933, #1766); Maths.h's
public table and MultNorm's bracket (#2968, #2818); ClumpModelInfo.cpp's bracket (#628); VehicleModelInfo.cpp's two
ifs (#2238); Events.cpp's ternary returns (#3464); AnimBlendSequence's bitfield (#3258); and plain locals or types in
Interior.cpp, InteriorGroup.cpp, BoneNode.cpp, BreakObject.cpp and fxEmitter.cpp (#3489, #2012, #2387).

Kept (unreadable): Pad.cpp's unused local (#2518); Physical.cpp's three unused locals (#1153) and dead
`CVector(0.0f, 0.0f, 0.0f);` statement (#2116); Ropes.cpp's two dead debug blocks (#2739). Kept as inlines outside
their own header (the maintainer's second ruling of the day): GenericGameStorage's inline bodies in
GenericGameStorage.cpp and PCSave.cpp, and the header's note on them (#3382).
