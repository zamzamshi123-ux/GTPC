# Compiled objects can already emit copies nobody accepted

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: tools

**Symptom:** a run of small unplaced functions sits in front of a file whose code is matched (Vehicle.cpp's
6d09c0-6d0af0, font.cpp's 7185c0-7185f0), and earlier notes say they wait for code that wasn't compiled yet.

**Try:** compare every function in `build/src/*.obj` against the original's bytes at each unplaced address, with each
object's relocations masked, and keep only objects whose matched rows are near the address. On 2026-11-13 this found 13
copies the objects already emitted (`~CAEVehicleAudioEntity`, `CTimeCycle::GetSunCore*`, `CVehicleModelInfo::
GetComponentsUsed`, `CTrailer::NoSupportRequired`, `CCarPathLink::GetCoors`, CFontDetails's and CFontRenderState's
constructors and destructors, ...), and the leads that needed one declaration or one call changed (SetTypeVehicle,
GetRemapTxdIndex returning `int`). The script is `/home/owner/.cache/gtasa-pc/helpers/left2/copyscan.py` (run from a worktree after a build, with the unplaced addresses in `build/left2/left.txt`); byte-identical
candidates (bare `ret`, `mov eax, ecx`) still need the object's order or a caller to decide.
