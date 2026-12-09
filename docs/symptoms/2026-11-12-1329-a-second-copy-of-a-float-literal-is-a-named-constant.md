# A second copy of a float literal in the file's constants is a named constant

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: float

**Symptom:** in `CEventHandler::ComputeVehiclePotentialCollisionResponse` (4c0bd0) the scared-speed path loads its
centre width twice from 85bab4 (`fld [85bab4]; fld [85bab4]; fcomp fZero; test ah, 41h; jne`) and keeps that test,
while the min-avoid path's 0.7 test is threaded away and the branch laid out after the shake-fist block. cl 13 gave
`fld 0.175; jmp` with the test folded on every path and the min-avoid branch in line, whatever shape the if/else had.

**Cause:** 0.175's literal, `__real@3e333333`, is at 85a5c8 (EventHandler.cpp, trafficlights.cpp and PlayerPed.cpp all
alias it there). 85bab4 is a second 0.175, among EventHandler.cpp's strings and named constants, like
`CTaskComplexSeekEntity::ms_fTargetRadius` at 85bacc next to it. So it's a named `const float`. cl 13 loads a
`static const float` from memory and doesn't fold a compare of it, so the test stays in the one path that reads it:

```cpp
static const float sEdgeClipDist = 0.175f;   // Android's DWARF has the name, with no constant
...
if (CMaths::Abs(fForwardSpeed) > CVehiclePotentialCollisionScanner::ms_fMinAvoidScaredSpeed)
    fCentreWidth = sEdgeClipDist;
```

With the test written `if (fCentreWidth > 0.0f) { ... }` (`test ah, 41h; jne`; `<= 0.0f` gives `jnp`), the function
matches byte for byte.

**How to look:** where a float constant's label isn't the one `config/aliases` gives its `__real@` name, search the
rdata for the same bytes. If another copy is the literal, this one is a named constant or a static, and its neighbours
in the rdata say which file it belongs to.
