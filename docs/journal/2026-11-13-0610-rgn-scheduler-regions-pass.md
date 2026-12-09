# 2026-11-13: scheduler-region pass over the capped drafts (rgn)

**Done:** applied the 80-instruction region rule (symptoms 2026-11-13-0353 and 0442) to the capped drafts #2122 left
untried, then ran `capscan.py` over all 198 game drafts (52 have a capped block). `CHud::DrawCrossHairs` (58e020) went
from 58 to 26 bytes: the M16 branch matches with ch_pos_x and ch_pos_y written alike, each with its right-hand side and
its half-size product in brackets (six pseudo-instructions before the break, which then falls after the second Draw).
`CBike::ProcessControl` (6b9250) loses the second front wheel's `fAdhesiveLimit` brackets, so it's written as the other
two copies are (20 -> 18 instructions off by an aligned diff). Notes went on top of the comments of CRenderer::ScanWorld
(554fe0), ProcessAIHeli (4fee20), sub_45d060 (45d060), PlaceOnRoadProperly (6af420), ProcessPlayerJet (501650) and
CTrailer::SetupSuspensionLines (6cf1a0).

**Learned:** find the count first, then the form. Redundant bracket pairs (or `* 1.0f`) in the capped block's own lines
move its region break one node each, so a quick ladder of 1, 2, 3... pairs shows how many nodes the original had ahead
of the break, and whether a region is the cause at all. That count was exact in all four drafts where it was the cause:
ScanWorld needs 24 more nodes (its code then matches but the extra temporaries turn two TheCamera operands round),
ProcessAIHeli 6 more (7 bytes, the Apache branch left), sub_45d060 2 fewer (they're Forward's CVector(...) Y and Z
arguments), DrawCrossHairs 3 more (natural form found). Reading the issue order tells which way to go: an instruction the
original issues LATER than ours is in the next region in the original, so the break is earlier; a low-priority filler
(add esp, a store whose only successor is the region's exit, priority 2048) issued earlier means the same. Not regions:
PlaceOnRoadProperly (x87 stack in an 18-node block), ProcessPlayerJet (30-node block, latency), SetupSuspensionLines
(a store moved across a branch), DrawCrossHairs' last 26 bytes (register choice).

**Next:** the natural sources of whole groups of nodes are what's missing: ScanWorld's 24 (six per frustum line?) and
ProcessAIHeli's 6. Dropped float copies (0442) are the other kind of `#615`: a header or local form that passes floats
through more copies is the place to look, not more brackets. Capped drafts not looked at here (claimed in the last
hours or large): RenderHeatHaze/Render 4a1940/4a2c40, PrintMap, CRope::Update, CWeaponEffects::Render,
CreateRoadBlockBetween2Points, ProcessOneOccluder, CarWindscreenShatters, UpdateCarOnRails 436540 (38 instructions),
sub_70fae0 (22), DoHeadLightBeam 6e0e20. Helpers: build/x/regs.py (a function's regions, or one region's nodes and issue
order) and vr3.py (replacement variants with try-func bytes and the region summary) in .wt/rgn, copied to
helpers/rgn/.
