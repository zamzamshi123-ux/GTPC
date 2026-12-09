# A bool getter's copy that works in `al` wants `? true : false`; a byte getter's copy that extends returns `int32`

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: inlining

**Symptom:** an untried copy in an object's run that the object emits one instruction or two off, in the width of the result:

- the original computes the bool in `al` (`sbb al, al; inc al`, `xor al, al` / `mov al, 1`, or a bare `setne al` with no
  `xor eax, eax` ahead of the compare), where ours uses `eax` (`sbb eax, eax; inc eax`, `xor eax, eax` / `mov eax, 1`,
  `xor eax, eax; cmp ...; setne al`);
- the original zero- or sign-extends a byte member into `eax` (`movzx eax, byte ptr [ecx + 34h]`,
  `movsx eax, byte ptr [ecx + 35h]`) where ours loads `mov al`.

**Seen:**

- `CEntity::TreatAsPlayerForCollisions` (541f70, Physical.cpp's run): `return m_info.nStatus == STATUS_PLAYER;` gives the
  `eax` form. `? true : false` gives the original's bytes, but `CPhysical::ProcessCollisionSectorList` (54ba60), which
  inlines it, then differs by 580 bytes; the `if (...) return true; return false;` form does the same. `return GetStatus()
  == STATUS_PLAYER ? true : false;` gives both (`GetStatus()` returns `int32`), and `GetStatus() == STATUS_PLAYER` alone
  leaves the copy 3 bytes off.
- `CEntity::IsInArea` (407020, streaming.cpp's): `return (GetAreaCode() == area || GetAreaCode() == 13) ? true : false;`.
- `CPad::IsDisabled` (43e140, entryexits.cpp's): `return DisablePlayerControls != 0 ? true : false;` drops the
  `xor eax, eax` ahead of `cmp word ptr [ecx + 10Eh], 0`.
- `CEntity::GetNumLodChildren` / `GetNumLodChildrenRendered` (553110, 553150, Renderer.cpp's): returning `int32`, as
  Android declares them, instead of `uint8` / `int8` gives the `movzx` / `movsx`.

Every other matched user of these inlines still compared clean (`try-func.py --all`), and no declaration count changes.

**Try:** for a bool getter whose copy is one width off, `? true : false` round the whole expression; if an inlined user
then moves, read the members through their typed getters inside the ternary. For a byte getter whose copy extends, the
return type is wider than the member.
