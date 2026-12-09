# 2026-12-04: entryexits.cpp keeps its own precompiled header (#4885, pch2)

**Done:** precompiled_entryexits.h stays, and is now documented as the second approved exception to the one
precompiled header (user, 2026-12-04; Game.cpp's precompiled_game.h is the first, #4980). The evidence is in the
header's comment and on #4885.

**Evidence:** the original's entryexits.obj has CRect's and CEntryExit's copies first (43e020-43e090), then
CPlaceable::SetHeading (43e0c0, from Placeable.h, which the unit reads itself), then CVector2D() (43e0e0). Precompiled
copies come out in `.pch` order, and Rect.h includes Vector2D.h: CRect(CVector2D, float) takes a CVector2D by value, so
CVector2D has to be complete there. Under any one header that holds entryexits.h, Vector2D.h's bodies therefore come
ahead of Rect.h's, and CVector2D()'s copy comes ahead of CRect's. precompiled.h is shared by every unit, so no form in
entryexits.cpp can take Vector2D.h out of Rect.h's chain inside it.

**Gates:** in the PR.
