# 2026-12-02: entryexits.obj's CPlaceable::SetHeading copy in place (#4475)

**Done:** entryexits.obj's last copy out of order is now in place. entryexits.cpp reads Placeable.h right after
entryexits.h. Every function's bytes are unchanged, and `.bss` is the same.

**Why:** the original's run is Rect.h's and entryexits.h's copies first (CRect(CVector2D, float) 43e020 to
CEntryExit::GetCentre 43e090), then CPlaceable::SetHeading (43e0c0), then Vector2D.h's (CVector2D() 43e0e0,
operator-, operator=), then Camera.h's (43e130).
- Since #4782, the unit parses Rect.h and entryexits.h itself, and Vector2D.h is precompiled.
- The unit first read Placeable.h through Camera.h, after IplStore.h. That put SetHeading's body past Vector2D.h's
  precompiled ones.
- Reading Placeable.h right after entryexits.h puts its body where the run has its copy.

This is a copies-only line (the maintainer's 2026-11-28 12:43Z ruling), and the comment says so.

**Slots (scratch compiles, real cl 13, the unit's own `.pch`):**
- After `entryexits.h` through after `CutsceneMgr.h`: out 0.
- After `audiozones.h` or `clothes.h`: CVector2D() goes out.
- After `ColStore.h` or later: SetHeading stays out.

**Tried and not used:**
- libGTASA's DWARF defines SetHeading out of class (Placeable.h:234, after SetOrientation :217). Defined there, its
  body comes even later, and it stays out.
- Placeable.h in the unit's `.pch` ahead of Vector2D.h (any of six slots) places SetHeading. But Camera.h's
  `operator RwCamera*` and WarpGangWithPlayer (own) then go out.

Kit and numbers: zsrv's `fm/op/` (scratch `s/ee`, gate run `r/g/a1`).
