# 2026-11-12: Still-asm game functions, dc3 part 2: four copies by their header bodies

**Done:** 4 match.

- `610d30` `CPedModelInfo::CanPedDriveCars` (Population.cpp's run) and `4073a0` `CVehicleModelInfo::GetFlag` (streaming.cpp's):
  `test edx, eax; setne al` in the original, where `(mask & (1 << n)) != 0` gives `and`/`neg`/`sbb`/`neg`;
  `? true : false` gives it, as 2026-11-07-1509 found for a pointer.
- `720f00` `CCamera::IsSphereVisible2d` (specialfx.cpp's run): the original tests the call's result again
  (`test al, al; setne al`), which `? true : false` round the call gives. The by-value `IsSphereVisible`'s copy (420d40)
  doesn't, so it's this getter's own form.
- `40c1a0` `CStreaming::RemoveAnimations`: between `RemoveTxd` (40c180) and `RemoveScript` (40c1c0), in Streaming.h's
  declaration order, so streaming.cpp's; neither our streaming.cpp nor Android's uses it, and TaskAnims.cpp's object is
  the one that emits it, so it's accepted from there.

**Decided:** left `61c180` (`CWeaponInfo::GetReloadAnim`'s bytes, in TaskAttack.cpp's run, but neither TaskAttack.cpp
uses it), `706c20`-`706c50` (Shadows.cpp's run: a `lea eax, [ecx + 3Ch]` getter and two getters of a `short` at 0 and 2
times 1/4096, with no Android name that fits).

**Next:** as in part 1.
