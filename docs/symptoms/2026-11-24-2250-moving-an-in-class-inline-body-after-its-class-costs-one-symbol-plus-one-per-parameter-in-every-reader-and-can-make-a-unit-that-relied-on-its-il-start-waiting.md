# Moving an in-class inline body after its class costs one symbol plus one per parameter in every reader, and can make a unit that relied on its IL start waiting

Family: order

**Symptom:** you move a header inline's body from the class to after it, where libGTASA's DWARF defines it
([11-24-2250 (DWARF lines)](2026-11-24-2250-libgtasas-specification-dies-give-each-header-inlines-definition-line-so-an-in-class-body-the-dwarf-has-after-the-class-shows-which-inlines-waited-in-the-original.md)),
to free the functions that waited on it. The bytes stay the same, but count-fragile functions in units that never
call it break. And a unit that was fine before now has more functions out of place.

**Try:** price the move and re-check every unit the header reaches.

- **The cost is 1 plus the number of parameters, in every unit that reads the header** (il-dump: the keys move from
  the header on). The in-class declaration stays, and the definition after the class adds its own symbols, priced as
  a redeclaration is
  ([11-23-1300](2026-11-23-1300-a-declaration-costs-one-plus-its-parameters-named-or-not-and-keyframesinblocks-plus-one-fits-anywhere-ahead-of-weather-h.md)).
  `CPlaceable::SetOrientation(float, float, float)` was +4 (ordy, #4106). `CCamera::GetViewMatrix()` has no
  parameters and was +1, the +3 against +2 in
  [11-24-0731](2026-11-24-0731-an-inline-defined-after-its-class-costs-3-where-an-in-class-body-costs-2-and-an-include-move-pays-a-header-change-only-where-the-fragile-units-key-is-a-header-symbol.md).
  carctrl, ControllerConfig and Stats needed exactly -4 to keep. Placeable.h had nothing unbacked to remove (PC's
  non-const `HasFullTransform` has its copy at 5327e0). So #4106 took out two DWARF-only declarations that nothing
  defines or calls, `CSimpleTransform::SetTranslate(const CVector &)` and `CPlaceable::SetOrientation(const CVector
  &)`, 2 symbols each. #3883 had added them as a payment. Comments at both places say why they're gone
  (Placeable.h:32-34, 94-96). That gives up two declarations the original had, for the place of a definition it had
  too, so ordy left it to the maintainer, who merged it. aud55's audit found no cheaper payment that keeps them. The
  same three units need exactly -4, or +60..+64 in all, and moving CPlaceable's other inlines after the class, as the
  DWARF has them, only adds: 1 each for GetMatrix, GetRoll, GetHeading, GetRight, GetForward and GetUp, 2 for
  SetHeading, 4 for SetPosition(float, float, float) and 3 and 2 for the two TransformIntoWorldSpace, about 17 in all.
  Each of those would change waits too.
- **The other moves are priced the same way** (ordw, #4110, confirmed by cwprobe --full). Moving a
  body into its class saves what moving it out costs: `CAnimManager::GetAnimBlendAssoc(AssocGroupId)` in the class
  was -2, and `CModelInfo::GetColModel(int)` and `GetBoundingBox(int)` in it were -4, against +2 for
  `GetModelInfo(int)` out of it. `CMatrix::Translate(float, float, float)` out of the class was +4. Reordering
  definitions that are already out of the class (PtrList.h's lists' `Remove`, now ahead of the nodes' functions) or
  members that are already in it (Pool.h's flag accessors, now first) costs 0. So a set of moves toward the DWARF can
  pay for itself: #4110's five came to 0 in every fragile unit that reads ModelInfo.h, and +2 in SurfaceTable.cpp,
  which doesn't ([2353 (DWARF
  table)](2026-11-24-2353-libgtasas-dwarf-definition-lines-for-every-header-inline-find-the-headers-where-a-caller-waits-in-one-build-and-not-the-other.md)).
- **The body leaves the stretch of IL ahead of later inlines.** In the class, SetOrientation's body was part of the
  unit's own IL ahead of GetPosition's body after the class. Without it, PedIntelligence.cpp's scanners
  (`ScanForEntitiesInRange` and the four after it) waited for GetPosition, and the unit went from 7 to 14 out of
  place. Android's include order, `PedIntelligence.h` ahead of `Ped.h` (PedIntelligence.cpp:4-5, which #4066 had
  swapped), brought it back to the same 7, with the same `.data` and `.bss` order. That's the own-IL effect of
  [11-23-0530](2026-11-23-0530-androids-includes-dont-bring-held-back-functions-forward-what-comes-ahead-of-the-units-own-headers-does.md),
  working in reverse. So after a move like this, run `link7.py --compare` and compare every object's count, not only
  the units that call the inline, and try Android's include order first in any unit that got worse.
