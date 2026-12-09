# Static initialisers: nine files' blocks and Camera.cpp's globals (gc3)

**Done** (#383, #384): 47 initialisers and atexit functions matched, plus `CStencilShadowObject`'s constructor and destructor.

- carai.cpp (`8497a0`-`849840`) and Camera.cpp's block (`84d610`-`84d6b0`), `gHandShaker`, `StoreMatrixForMirror` and
  `gHCM` (`84d6d0`, `84d740`, `84d770`, with `8563b0`, `8563e0`, `8563f0`) compiled from the files as they were.
  `gIdleCam`'s `84d720`, which #1404 left for the name check, passes it now.
- Camera.cpp gained `TheCamera` (`84d700`, `856410`) and `gpCamColVars = &gCamColVars[gCurCamColVars]` (`84d750`, as
  Android's). Defined in place they renumbered two function statics' guards (`$S25`, `$S26`) and the link failed, so
  they go at the end of the file with gIdleCam's, as that comment already said.
- StencilShadows.cpp: Camera.h and handlingMgr.h for its block (`854aa0`-`854b40`), and `aStencilShadowObjects[64]`
  defined with an out-of-line empty constructor and destructor (`70f8d0`, `70f8e0`), which `854b60` hands to
  `__vector_constructor` and `856ae0` to `__vector_destructor`.
- specialfx.cpp's `856bc0`, the atexit function of AddWeaponStreak's static `MatLTM`, compiled as it was.
- By their `.bss` neighbours (the new symptom file): worldscan.cpp (`855550`), zonecull.cpp (`855570`-`855610`),
  mblur.cpp (`854ff0`) and a new code-less lightning.cpp (`854fd0`). By `.rdata`: AnimBlendAssociation.cpp (`84bed0`,
  whose 0.005 comes right before CAnimBlendAssociation's vtable). TaskCounter.cpp (`852440`-`8524e0`) is code-less, the
  one Android file between TaskCollisionResponse.cpp and TaskEmergencyServices.cpp.

**Left:** blocks with two candidates still (`84d9f0` Debug or Directory, `84e110` MapStats or ModelIndices, `84f440`
InteriorBedroom or InteriorGroup, `84f9a0` netload or network, `850dd0`), `84e3e0` (PtrList.cpp, #165), `852380`
(#257), TaskJumpFall's (#261), audio files' blocks, `8544d0` (PlantSurfPropMgr, whose PC code is in
PC_PlantsMgr_overlay.cpp) and the atexit-only initialisers whose function is a bare `ret`, which have no key.
