# 2026-12-02: pickups.obj's WeaponGroupSharesAmmo in place, through rule E1 (#4475)

**Done:** pickups.obj's last out-of-order copy is now in place. Two changes:
- pickups.cpp includes `Weapon.h` first, ahead of `TaskJumpFall.h`. Weapon.h's line comes up from the tail.
- pickups.cpp moves from SHORT_PCH_UNITS to PLACEABLE_PCH_UNITS. That header already exists and holds the maths
  headers and Placeable.h.

Every function keeps its bytes and relocations, and `.bss` is the same.

**Evidence (rule E1, misc, #4475):** under `/Yu`, a header constant with a dynamic initialiser
(Camera.h's `MIN_HORIZONTAL_ACCEL`, handlingMgr.h's five) gets its `_$E` only if the unit reads it. When the unit
parses the header itself, the `_$E` is always there.
- pickups.obj has Camera.h's `_$E`, and nothing in pickups reads the constant. So the original parsed Camera.h
  itself.
- It also parsed every header that needs Camera.h. Weapon.h needs it through BaseModelInfo.h, whose in-class
  GetLodDistance reads TheCamera. Physical.h needs it too.
- So no `.pch` puts WeaponGroupSharesAmmo (454920) ahead of Physical.h's SetIgnoresExplosions (454940). Precompiling
  Weapon.h or Physical.h loses the `_$E` (cen13, misc).
- Only the unit's own include order can place it, so Weapon.h has to come ahead of TaskJumpFall.h, which reaches
  Physical.h through Ped.h.

**Measured:**
- With that alone, `CPickup::IsPickUpCloseEnoughForObjects` waits for `CPlaceable::GetPosition` (misc's k1).
- Precompiling Placeable.h, which doesn't reach Camera.h, removes the wait. It works at any of the short list's 18
  slots, and PLACEABLE's and EMPTY's headers give the same result.
- PLACEABLE is an existing header, so no new header is needed.
- Adding Placeable.h to the short header itself costs gamelogic, Events and Heli.

The include order is fitted to the original's layout (the maintainer's 2026-11-28 12:43Z ruling), and the comment says
so.

Kit and numbers: zsrv's `fm/e1/` (scratch `s/`, gate runs `r/g/b0` and `r/g/p1`). The per-unit E1 table for all 372
game units is `fm/e1/e1-table.txt`.
