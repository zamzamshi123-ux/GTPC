# 2026-11-14: solo8, two copies placed by their first emitter

**Done:**
- `420d90` `CEntity::GetIsStuck` (carctrl.cpp's run, after its `IsSphereVisible` copies): carctrl.cpp emits it now, and
  it's the earliest file in `.text` that does (Physical.cpp, Ped.cpp, Vehicle.cpp, PedIntelligence.cpp,
  TaskJumpFall.cpp, Object.cpp, Bike.cpp and train.cpp all come later). cp3 (2026-11-12-0157) found nothing compiled
  with its bytes then.
- `5e9f10` `std::_Ptr_cat<_Ptrit<CVector>, _Ptrit<CVector>>` (PedAttractor.cpp's run of `_Ptr_cat`s): Game.cpp
  holds the `const CTask **` overload at 53c4e0, which comes first in `.text`, so PedAttractor.cpp's own copy of that
  one was dropped by the linker. The only name PedAttractor.obj still has unplaced with these bytes is the `CVector`
  iterator overload, and nothing else emits it. left2 (2026-11-13-1450) left the slot undecided.

**Learned:** nothing new: cp2's rule (the slot with the name's bytes in the run of the first file that emits it).

**Next:** 53c4f0/53c530 (Game.cpp) are two bare `ret`s for one unplaced name, `_Destroy<const CTask *>`, so neither is
decided yet. The 5eccb0 row covers two functions, `vector<CPedAttractor *>::_Xlen` (0x80) and `vector<CPed *>::_Buy`
(5ecd30, 0x60), which PedAttractor.obj both emits unplaced. It needs splitting in functions.csv and link.txt.
