# 2026-11-09: CTaskComplexBeStill copies listed under savegame_overlay.cpp (#219)

**Done:** `CTaskComplexBeStill::Clone` (5f6680, with its funclet at 83deb0) and `~CTaskComplexBeStill` (5f6700), listed
in #219, are inline copies PedGroup.cpp already emits, and each matches its copy byte for byte, so they're recorded
there with no new source.

**Learned:** their labels (`clone_Class__...`, `1Class__UAE_XZ`) aren't read by `c++filt`, which is why earlier scans
missed them.

**Left:** the rest of #219, as before.
