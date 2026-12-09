# 2026-11-13: CWeaponEffects::Render matches (ch10)

**Done:** `CWeaponEffects::Render` (742cf0, 3888 bytes, #332) went from a draft 871 bytes off to a match, in three steps
read off the asm:

- the co-op arrow's `triPts[0].x += TEST_EXTRA_TRI_SIZE * 0.1 * fTempPedCos;` (the double constant grouped with the size,
  as Android's folded `fTempPedCos * 1.5` has it): the original doesn't share `fTempPedCos * TEST_EXTRA_TRI_SIZE` with
  the lines below, and ours did. That also put `fOuterRadius` and the players pointer in their slots (871 -> 36 bytes);
- the triangle loop's six lines as `-(r + increment[C]) * CMaths::Sin(DEGTORAD(angle) + m_fRotate)`: three scheduler
  nodes fewer in the loop's first region (36 -> 12 bytes);
- the arrow's second triangle with the first one's offsets in brackets before the `* 0.8f` in the two lines that had
  none: two nodes more (12 -> 0).

`WeaponEffects.h` declares `Render` unconditionally now. The build still matches with it, so no pad flipped
(Init_overlay.cpp, Camera.cpp, Vehicle.cpp, Weapon.cpp, PlayerPed.cpp, replay.cpp, gamelogic.cpp and TaskPlayer.cpp
include it).

**Learned:** two symptom files: a float product the original recomputes wants the double constant grouped first
(2026-11-13-0639-a-product-cl-shares...), and two weaving differences a region apart give the number of nodes to look
for, with a minus on the first factor being free (2026-11-13-0639-two-weaving-differences...).

**Decided:** no FAKEMATCH tags: the three forms are each the same in every line they apply to, and two of them are
Android's own grouping. Where PC's source differs from Android's is in the comment above the function.

**Next:** #332's `CWeaponInfo_ctor`/`_dtor` (743c30, 743c40) are still in asm; they belong to WeaponInfo.cpp's inline
copies and weren't looked at.
