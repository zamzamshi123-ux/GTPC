# Untried copies, round 5: the alignment sweep over every free unit, folders up to Interiors (nunt5)

Round 4 (#1939) named copies by aligning each object's function order with the original's slots. This round ran its
aligner, plus a looser check (the one unaccepted object function with a slot's bytes between two of the object's own
anchors, no other untried slot nearby with those bytes, no lower-address object defining the name) over every game object
in folders up to Interiors (another agent took the folders from M on), skipping units an open PR touches and taking only
slots whose issues had every recent claim released.

56 copies matched:

- 17 were already in their emitters' objects (garages.cpp, player.cpp, Events.cpp, AudioEngine.cpp, UserTracks.cpp,
  gamelogic.cpp, script13.cpp), and 7 more once #1939 landed and freed EventHandler.cpp, setpieces.cpp, Entity.cpp,
  FileLoader_overlay.cpp and script10.cpp.
- 31 came out of drafts: the sweep run over `build/src-nonmatching`'s objects found copies only a draft uses, and taking
  that draft out of `#ifdef NONMATCHING` (still recorded as a draft) brought them out without moving any matched function
  (script13, script11, script9, script6, script7, Events, player, carai; carai.cpp also needed its draft-only
  declarations un-gated in carai.h and TaskBasic.h). Symptom 0740.
- One from Android's dead `int32 spaces = ...->GetNoOfUsedSpaces();` in `CPools::ShutDown` (symptom 0741).
- Five CRopes crane setters after renaming the asm label `_controlledCraneNumber` to `CRopes::PlayerControlsCrane`'s
  Itanium name.

Left: Pools.cpp's other fourteen `GetNoOfUsedSpaces` copies (Android has only one such line); hud.cpp's `588840`
(`CTaskSimpleUseGun::GetSkipAim`, from the `DrawCrossHairs`-area draft, while another agent holds hud.cpp); Events.cpp
slots whose bytes several of its getters share (`4abd50`-`4abd70`, `4abe30`, `4abe40`, `4abf10`, `4abfa0`, `4abfb0`);
`56da30`/`56da40` (two `[ecx+0Ch]` getters, the second is not EnterCar's as script11.cpp's copy comes first); bare `ret`s
and PC-only getters with no Android name (Renderer.cpp `553110`-`5531b0`, Pad.cpp `53fb40`/`53fb60`/`541320`/`541a60`).

Helpers: `/home/owner/.cache/gtasa-pc/helpers/nunt5/` (README.txt lists them).
