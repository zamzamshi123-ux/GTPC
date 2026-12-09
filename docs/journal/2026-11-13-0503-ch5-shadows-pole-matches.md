# 2026-11-13: Shadows.cpp: StoreShadowForPole matches, RenderStoredShadows' term order is Android's unused local (ch5)

**Done** (#299):

- `CShadows::StoreShadowForPole` (70c750) matches, from 45 bytes off: the displacements are `-(Length * 0.5f) * sun.x`,
  the bracket closing after the half length. It's in `config/rewritten.csv` as patched (70c760-70c768), and compares
  byte for byte all the same, so it's `matching`, not dual.
- `CShadows::RenderStoredShadows` (70a960) is still a draft, 1121 to 750 bytes and 352 to 124 differing lines:
  Android's unused `CColPoint TestColPoint;` is declared again, which puts every dot product's terms in the original's
  order, and V lost its outer brackets. What's left is the order of instructions in the four water corners.
- `CShadows::CastShadowEntityXY` (7086b0): unchanged at 229 bytes. A sweep of 1 to 32 dead locals found nothing better,
  which is noted on it.

**Learned:** `docs/symptoms/2026-11-13-0503-*`: a bracket pseudo-instruction between a product and its negation delays
the x87 chain inside one region (no region break involved), and an unused class local of Android's standing for a pad.

**Decided:** `-(Length * 0.5f) * sun.x` isn't tagged: it's a bracket in another place than Android's, not bent code, and
the PR says so for the Android project.

**Next:** `RenderStoredShadows` wants three more bracket pseudo-instructions in the first water corner's U or ahead of
it (its comment has the evidence), without changing the count that orders the dot products.
