# 2026-11-13: clouds.cpp: RenderBottomFromHeight and VolumetricCloudsRender match, RenderSkyPolys is down to its order (ch5)

**Done** (#226):

- `CClouds::RenderBottomFromHeight` (7154b0) matches, from 360 bytes off. The first loop's offsets are Android's
  `CVector`s again, built with constructors and their zero members where they're set, with Android's sums in full, and
  the highlights read the time cycle's getters as Android's do.
- `CClouds::VolumetricCloudsRender` (716380) matches, from 592 bytes off. Android's `posCreate +=
  pVehicle->GetPosition();` was right; what kept it from compiling as the original was three differences in the loop
  further down: `fDist` worked out ahead of the test that uses it, the fade's test the other way round (`alphaCloud == 0
  || fCloudDistance > max` first, the sum in the `else`), and no `n > 0 &&` in the full-buffer test (as in
  `MovingFogRender`).
- `CClouds::RenderSkyPolys` (714650) is still a draft, 1947 bytes off from 2621, but now with the original's frame, stack
  slots and instructions between each pair of calls: `Right * 1.4f` written at each use, and `-Forward + Right * 1.4f`
  where Android has `Right - Forward`. What's left is the scheduler's region edges, 6 pseudo-nodes off in the first
  poly.
- `IsEnvirinmentMappingSupprted` (5d8980) wasn't touched: zsrv's blk2 holds it.

**Learned:** the four files of `docs/symptoms/2026-11-13-0442-*`: an expression written at each use for a vector the
original keeps on the x87 stack; zero members of a constructor-built vector deciding which sums are shared; a branch
that waits on a mismatch elsewhere in the function; and the scheduler's 82-node regions, with the `#615` nodes that
dropped float copies leave.

**Decided:** `RenderSkyPolys` stays outside `#ifdef NONMATCHING` as before (its inline copies are needed), with its asm
linked. The differences from Android's text in the two matched functions are this build's, not bent code: no tags.

**Next:** `RenderSkyPolys` needs the form that passes its floats through six more copies by the first poly's second
argument (and more later). The probe is in its comment.
