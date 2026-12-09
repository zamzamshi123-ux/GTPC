# 2026-11-12: PedAttractor.cpp's leftover inline copies (pattr)

**Done:** the 11 PedAttractor.cpp leads round 9 (#1996) left because the unit was claimed. PedAttractor.cpp's object
already emitted every one; config rows only, no source change:

- `CPedAttractor::GetEntity` (`5e9580`, filed under Ped.cpp), `CPool<CPedAttractor>::GetSize` (`5e98a0`)
- `std::_Destroy<CVector>` (`5ea080`), `allocator<CVector>::destroy` (`5eadd0`)
- `_Destroy_range` with `_Nonscalar_ptr_iterator_tag`: `<CPedAttractor*>` (`5eb380`), `<CVector>` (`5eb450`)
- `_Destroy_range` without the tag: `<CPed*>` (`5eb810`), `<CVector>` (`5eb9c0`)
- `vector<CPedAttractor*>::clear` (`5ec3b0`), `vector<CVector>::_Tidy` (`5ec3e0`), `vector<CVector>::~vector` (`5ec820`)

Each slot's bytes are shared with other copies (a bare `ret`, `ret 4`, `mov eax, [ecx+8]; ret`, or the
delete-and-zero `_Tidy` body), so the names come from the object's function order. Between already-matched neighbours
the order matches the original's slots one for one. PedAttractor.cpp is the first object to define each name (TaskBasic.cpp
also emits `GetEntity`, later). The two getters read a member (`[ecx+8]`), not an immediate, so symptom 1051 doesn't
apply.

**Learned:** nothing new. `5e9580` is filed under Ped.cpp in functions.csv but belongs to PedAttractor.cpp.
