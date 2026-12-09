# 2026-11-21: hdr, Floater.h's three DWARF declarations

**Done:** cBuoyancy gets `UnderWaterLevel(const CVector &, CVector, tWaterLevel *)` after FindWaterLevel (private, the
DWARF's place) and `GenerateWaves()` and `IsSkipping()` after GetWaterLevel (Android's Floater.h:62-63 and the
DWARF), without bodies. No unit of libGTASA defines them (Android's `defsites.py --all`) and this build has no code
for them. Found with `tools/header-pool.py Vehicles/Floater.h`.

**Count:** +6 in every unit that reads Floater.h; the only count-fragile one is train.cpp, whose 6f8170 keeps at all of
-12..+12. The full build matches.

**Also:** libGTASA names ColTriangle.h's anonymous axis enum `COLTRIANGLE_AXIS_POSX`..`NEGZ`, as ours does; Android's
`PRINCIPAL_AXIS_*` are its own (gtasa-android-matching#2707). header-pool.py listed ours as `drop` because
dwarf2h's headers leave anonymous enums' enumerators out.
