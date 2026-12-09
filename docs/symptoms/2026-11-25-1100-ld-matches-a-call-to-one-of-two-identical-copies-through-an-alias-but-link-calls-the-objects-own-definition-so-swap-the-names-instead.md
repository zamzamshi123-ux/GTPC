# ld matches a call to one of two identical copies through an alias, but LINK calls the object's own definition

Family: data

**Symptom:** two functions of a file have the same bytes (two destructors that store the same base vtable), the
original's calls go to the second, and config/aliases/ sends the name the object calls to the other name. ld's link
matches, because the script's assignment beats the object's own definition. LINK has no such override: the object
defines the name, so its calls go to that COMDAT wherever the emulated order puts it, and `link7.py --emulate-order
--compare`'s whole-file comparison shows the `jmp`s' displacements off by the distance between the two. script10.cpp's
`~CEntitySeekPosCalculatorStandard` (46a5e0) and `~CEntitySeekPosCalculator` (46a610): the funclets of
`CTaskComplexSeekEntity<CEntitySeekPosCalculatorStandard>`'s constructor and destructor (837e30, 837e50) and
PedGroup.cpp's ComputeResponseGather (83e270) call 46a610, and nothing calls 46a5e0.

**Try:** check which copy the object's code calls (`objdump -r` of the funclet: `??1CEntitySeekPosCalculatorStandard`)
and which one nothing calls (the base's, which cl emits anyway), then swap the two rows' names in config/matched/ and
drop the alias rows. Same bytes, and LINK's image loses the 3 differing `jmp`s (lft, 2026-11-25, #3736).
