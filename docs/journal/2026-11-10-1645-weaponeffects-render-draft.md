# CWeaponEffects::Render is a draft

One of the two functions of WeaponEffects.cpp still in asm (#332, 742cf0, 3888 bytes; CWeaponInfo_dtor is the other), translated from Android's.
It's 0xf16 bytes against 0xf30. The flight lock-on and the two-player block match; what's left is all in the standard
crosshair, listed in the draft's comment: two stack slots swapped (fOuterRadius and the loop's pointer into
`CWorld::Players`), the co-op arrow's inline dot products (the original goes x, z, y) and where its constant arguments
are pushed, and two small scheduling spots.

This build differs from Android's in several places, all written in: the screen test calls `CalcScreenCoors` with
`false, false`; the triangle angles are `(i * 120.0f) * PI / 180.0f` (the brackets keep `i * 120` apart, which the
other two angles share) and the offsets are negated and `ScreenCoords` added after; `m_fScale` is clamped in one
`CMaths::Max(CMaths::Min(...))`, which the original calls out of line; `m_bLockedOn` is set in an if/else (the original
stores the two constants); the clear timer is tested `> 0`. The co-op arrow has one size static (15.0, 8d6140) where
Android has 15, 7.5 and 1.5, and its apex is `triPts[0]`; the passenger's crosshair is drawn whatever the ammo and 10
wide, and the lock-on box only needs a target. `CalcScreenCoors` isn't compared with `== true`.

Its eight function statics have hand-written alias rows (`--draft` writes none), and `Render`'s declaration and the
draft's includes are under `#ifdef NONMATCHING`.

Tried without effect: both orders of the arrow's `DotProduct` arguments, unused locals at the top for the slots, and
other spellings of the `ScreenCoords` add (`CVector2D +=` made the frame worse).
