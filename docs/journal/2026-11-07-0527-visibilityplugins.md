# 2026-11-07: CVisibilityPlugins from source

**Done.** All 105 functions of `Game/RwStuff/VisibilityPlugins.cpp` (#324) match, the file's inlines included: `CLinkList`'s
constructors, `Init`, `Shutdown`, `Clear`, `Remove` and `InsertSorted`, and `CLink`'s `Insert`, `Remove` and `GetPrevious`,
which cl emits here for both types.

**Learned.** `RenderAtomicWithAlpha` is PC's own: it lowers the materials' alpha around the render and restores it, for at most
152 materials. `CalculateFadingAtomicAlpha` has no `GetFadeDistMult` and no 0.8. `RenderFadingEntities` has no blending passes,
`InsertEntityIntoSortedList` only tests `MI_GRASSHOUSE`, and `SetRenderWareCamera` has no `GetPedDistMult`. The `Insert*`
functions are byte returns, as `setne al` with no `xor` shows. Without `#include <new>`, `new[]` is `??2` and the wrong alias
gets written: `--all` calls that a function going to two addresses, and a draft elsewhere fails to link.

**Decided.** `setAtomicVisibilityFlagsCB` and `clearAtomicVisibilityFlagsCB` keep the asm's names, not Android's
`setClumpForAllAtomicsFlagCB`, as `try-func` checks them against the labels. `RenderWeaponPedsForPC`'s two steps are #814.
