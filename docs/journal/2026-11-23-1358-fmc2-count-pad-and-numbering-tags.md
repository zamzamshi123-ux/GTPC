# 2026-11-23: fmc2, the FAKEMATCH tags about counts, pads and temporary numbering

**Done**
- #3856 (baclump.c): DestroyClumpLight and DestroyClumpCamera are back at Android's place (after ClumpDeInitLightExt),
  paid by Android's own includes. Android's baclump.cpp includes 21 headers; this tree has 10 of them that baclump.c
  didn't include (world/balight.h, world/baworobj.h, src/bacamera.h, plcore's babinary.h, baerr.h, bamatrix.h, bamemory.h,
  bastream.h, batkreg.h, bavector.h), and baframe.h now comes ahead of bapipe.h as in Android's list. Every one only
  declares functions and types PC has (the `_rw*Open/Close` module functions, the globals' types, cameraTKList's extern),
  so nothing is defined and `.data`/`.bss` don't change. baerr.h's RWERROR (core ID) is #undef'd ahead of the file's own
  world-plugin RWERROR.

**Learned**
- VC6's symbol cost of each include, ahead of atomicTKList (il-dump.py, 8014 before): balight.h 18, baworobj.h 7,
  bacamera.h 19, babinary.h 12, bamatrix.h 7, bamemory.h 19, bastream.h 22, batkreg.h 5, bavector.h 32, baerr.h 18:
  159 in all, 31 mod 64. A type with members costs one per member besides its name, as cl 13's front end does.
- RpClumpClone's window, with the pair at Android's place and n scratch `extern int`s ahead of the TKLists (never
  committed): it matches for n = 21 to 44 and differs at 0-20 and 45-63 (the 2026-11-15 rwext sweep found 26-41 in a
  different layout). Without baerr.h the includes are 141, 13 mod 64, outside the window; with it, 31 is mid-window
  (10 room below, 13 above). The missing eight of Android's includes, once they exist, will move it again.

- The other count, pad and numbering tags. The function-local ones (C2's temporaries: #2345, #2371, #2671, #3014,
  #1153, #2216, #2518 and the dead-block and bracket probes) don't follow the unit's serial (fmpch, 2026-11-20). So a
  backed payment for them has to be local, a DWARF local ours lacks. A scan of libGTASA's DWARF locals against our
  bodies (every non-inlined local's name searched for in our function) finds none missing in CBike::ProcessControl,
  CPlane::PreRender, CCustomRoadsignMgr::CreateRoadsignAtomicA, CCarCtrl::PickNextNodeRandomly or
  CPhysical::ApplyCollision(CEntity *). Each pad stays, as each issue says.
- #3258's KeyFramesInBlock was landed by rmd (#3949) while this ran. One lead I measured nothing for: Android's
  Renderer.h defines SetIsLoadingPriority and IsLoadingPriority out of the class, where ours has in-class bodies.
  header-pool.py costs an in-class body at 3 more than a bare declaration, so that form is a backed change of count
  ahead of weather.h, size to be measured with il-dump.

**Learned (counts)**
- A VC6 unit's symbol window can be paid by Android's include list. For RenderWare, Android's .cpp includes the SDK's
  internal headers, where ours includes the public rwcore.h/rpworld.h. Each internal header this tree has is a backed
  declaration source that defines nothing.

**Next**
- The same lever for other RenderWare files whose drafts or tags name a symbol window: compare Android's includes with
  ours.
