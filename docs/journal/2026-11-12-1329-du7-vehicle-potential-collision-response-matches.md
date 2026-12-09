# 2026-11-12: du7, ComputeVehiclePotentialCollisionResponse matches

**Done:** `CEventHandler::ComputeVehiclePotentialCollisionResponse` (4c0bd0, patched by SecuROM) matches byte for byte
with cl 13 and is accepted. The scared-speed centre width is `sEdgeClipDist`, a `static const float` of 0.175 (the
original has its own copy at 85bab4, apart from the 0.175 literal at 85a5c8), and the centre test wraps the rest as
`if (fCentreWidth > 0.0f)`. Both together give the min-avoid branch's out-of-line layout, the kept test and the epilogue
(`docs/symptoms/2026-11-12-1329-a-second-copy-of-a-float-literal-is-a-named-constant.md`). VC10 is still 4 bytes off
Steam's 4ca0b0, in bCanPedSeeCar's dot product, which no longer matters as cl 13 matches.

Also tried and left, each under 15 tries:

- `GenerateRoadBlocks` (4629e0): inverting the outer wanted/vehicle test, either way, doesn't move the post-loop block.
- `CRadar::DisplayThisBlip` (583b40): `return a || b;`, `return force == n;` and one combined `if` per group: the
  shared `return true` stays at the end.
- `CPhysical::ApplyFriction` (545980): cl 13 is 13 bytes off (Mb's copy scheduled after the first pop). Vb after the
  normal, the normal after the masses, `* (1.0f / Va)` and the masses swapped are all worse.

**Learned:** a float constant whose label isn't its `__real@` alias is a named constant; the rdata says so before the
code does.

**Next:** look for other drafts whose float constants sit at a second copy of a literal.
