# All-sites bracket sweep over the near-miss drafts (nall)

Bracketing every call of one inline in a function at once had matched drafts that bracketing one site at a time never
did (RenderString, five Camera drafts in #1900). This ran it mechanically over the 202 near-miss drafts scoring 0.70 or
more: 22 had matched meanwhile, 19 were skipped as #1890 touches them and one has no source (an implicit operator=), which
left 160.

For each draft, every name it calls was tried in turn with all of its call sites bracketed (`(DotProduct(a, b))`,
`(v.Magnitude())`, `(CMaths::Abs(x))`, `(HUD_X(64.0f))`; 2588 tries, out-of-line callees included, whole-statement calls
`f(x);` left out), scored by normalised differing instructions; where one helped, a second name on top; then the
parentheses search (pg3's candidates) from the best state, up to 200 tries each. Script:
`/home/owner/.cache/gtasa-pc/helpers/nall/sweep.py` (batches every draft of a unit into one compile per round).

Result: no draft matched. Only 57 of the 160 changed at all for any name, and 11 improved:

| Draft | Before | After | What moved it |
| --- | --- | --- | --- |
| `CCollision::ProcessSphereTriangle` 416ba0 | 211 | 132 | brackets round each edge case's `(... ).Magnitude()` right-hand side (parentheses search, not a single name) |
| `COccluder::ProcessOneOccluder` 71e5d0 | 88 | 71 | every DotProduct, then GetRotX |
| `CHud::DrawCrossHairs` 58e020 | 69 | 57 | every HUD_X, then HUD_Y, then one right-hand side |
| `CTrain::ProcessControl` 6f86a0 | 77 | 70 | every GetLengthFromStart, then CalcDistanceToForbiddenTrainCrossing |
| `CCarCtrl::PickNextNodeToChaseCar` 426ef0 | 187 | 175 | every GetCoorsX, then GetCoorsY |
| `CProjectileInfo::Update` 738b20 | 261 | 245 | every CMaths::Abs |
| `CVehicle::FlyingControl` 6d85f0 | 802 | 758 | every DotProduct, then Min, then one product |

Smaller: `CAutomobile::PreRender` 6aab50 609 to 605 (DotProduct), `CCam::Process_M16_1stPerson` 5105c0 305 to 302 (Cos), `CEntity::PreRender` 535fa0 161 to 159 (Max), `CMenuManager::PrintMap` 575130 120 to 119 (StretchX). The first three are committed as
draft changes with notes in their comments; the rest are only listed here.

The drafts this sweep reached had mostly been through the parentheses searches already, and their remaining differences
are frames, slots and structure, which brackets round calls don't touch. The earlier wins came from functions whose
difference was x87 operand order in a run of identical inline calls (unrolled dot products, repeated magnitudes).
