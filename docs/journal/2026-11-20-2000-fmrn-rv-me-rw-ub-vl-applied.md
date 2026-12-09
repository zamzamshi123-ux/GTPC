# 2026-11-20: fmrn, sub-classes RV, ME, RW, UB and VL applied (#3296)

**Done:** the maintainer accepted five of fmrn's #3296 sub-classes as the original's source (2026-11-20). Their 20
tags become plain notes naming the sub-class, and CONTRIBUTING.md's "Accepted as the original's" list gains them.
#795, #529, #2486, #3460 and #3467 have no tags left and close.

- **RV (10 sites), PC's own code excludes mobile's form:**
  - #3489's five RwRGBA colours: ClothesBuilder, glass, PostEffects, skidmarks and clouds;
  - PlayGunSounds' reciprocal;
  - CWeather::Update's bPlayerClimbing;
  - #2933's Xaxis (Shadows.cpp);
  - #3324's nFoundBoats (boat.cpp) and actualNumHardwareChannels (AEAudioHardwarePC.cpp).
- **ME (4), mobile edited the function there:**
  - #3489's fCamOrientation (TaskPlayer.cpp);
  - #2197's offsets at the top of DrawCrossHairs;
  - #795's CLAMP8 and its txd locals.
- **RW (3), libGTASA's RW build isn't PC's SDK objects:** #529 (rpskin.c), #2486 (bacamera.c), #3467 (bageomet.c).
- **UB (2), brackets libGTASA's columns can't see:** #3460 (PedGeometryAnalyser.cpp), #2808's whole-product bracket
  (Main.cpp).
- **VL (1), Android's own unused declaration:** #3489's IsFollower `b`.

**Left tagged:** #2197's zero store in both arms, which is a pad. Class CS (#2238, #2244, #2686) and #3324's
TargetCoors stay as debt.

**Gates:** see the pull request. Only comments change.
