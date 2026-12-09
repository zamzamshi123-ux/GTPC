# cl 13 compiles the precompiled header's inlines at the end of the unit, and their users wait for them

Family: tools

**Symptom:** after #3750's reorders, most of the functions still out of place are held back "for a header inline"
(docs/symptoms/2026-11-21-2244-*), and no definition order puts them back: credits.cpp comes out Stop, Start (the
original has Start at 7170e0, Stop at 717100), restart.cpp's CRestart::Initialise waits for `CVector(float, float,
float)`, script3.cpp's ProcessCommands600To699 for CPlaceable::SetOrientation. The inline is the cause only when it
comes from the precompiled header. Scratch compiles of a two-line header precompiled with `/Yc` and used with `/Yu`, and
of credits.cpp (ord3, on 878f4f3b0):

- A function that calls an inline of the precompiled header, inlined or not, waits until that inline is compiled, and
  cl compiles those inlines after all of the unit's own functions. So it comes out after every function that doesn't
  wait. `void A() { g = T::get(); } void C() {...} void D() { g = fr(); } void E() {...}` comes out C, E, `T::get`,
  `fr`, A, D. A plain `inline` function of the unit, an in-class body of a struct in the unit or one in a header the
  unit includes itself (credits.h's `AreCreditsDone`) is compiled at once, and its user comes out where it's defined.
- An inline of the unit's own headers that calls one of the precompiled header's waits too, and so do its users:
  Placeable.h's SetOrientation calls CMatrix's (matrix.h is reached by the precompiled header), so script3.cpp's
  ProcessCommands600To699 comes out after 700To799.
- Nothing tried made such an inline ready earlier: the `/Yc` unit calling it, taking its address in a global
  (`int (*p)() = &T::get;`), an in-class body of the unit's own header calling it, `/FI` or a plain `#include` of the
  precompiled header, `/Zi`, `/Z7`, `/Ob1` or `/Gm`. Without `/Yu` (`GTASA_PCH=0`), or with an empty header
  precompiled (`GTASA_PCH_FILE`), nothing waits: credits.cpp comes out Start, Stop.

What it means for the original: its credits.cpp was built with `/Yu` (its `.bss` is in reverse definition order,
CreditsStartTime ahead of bCreditsGoing), and its Start is ahead of Stop, so in its unit `CTimer::GetTimeInMilliseconds`
wasn't an inline of the precompiled header. Ours has Timer.h in it (src/Game/precompiled.h, from pchbss's `.bss`
evidence). The two kinds of evidence disagree for Timer.h, and maybe for more.

**Measured** (`build.compile_source` of all 366 game units with an empty precompiled header, against main's build; three
units don't compile without it: AEDataStream.cpp, AEWaveDecoder.cpp, hud.cpp): 840 of the units' functions out of place
with the real header, 829 with the empty one. 65 units come out better (150 fewer), and 35 of them in the original's
order exactly: credits.cpp, restart.cpp, script3.cpp, Lines.cpp, worldscan.cpp, VehicleAnimGroupData.cpp,
audiozones.cpp, Timer.cpp, Quaternion.cpp, the four AnimBlend*.cpp, RpAnimBlendClump.cpp, Pad.cpp, script.cpp,
script5.cpp, tag.cpp, user.cpp, loadingscreen.cpp, font.cpp, handy.cpp, TaskPartner.cpp, BoneNode.cpp, TxdLoad.cpp,
GenericGameStorage.cpp, the CustomBuilding pipelines, CarFXRenderer.cpp, PC_PlantsMgr_overlay.cpp, ProcObjects.cpp,
WeaponEffects.cpp, AETwinLoopSoundManager.cpp, AEWaterCannonAudioEntity.cpp and roadblocks.cpp. 54 come out worse (139
more), but their definitions were put in the order that's best under the real header (#3765 to #3778), so that count
isn't a fair one: QuadTree.cpp goes from 2 to 5, Camera.cpp from 71 to 77, fx.cpp from 0 to 11. The inline copies
the better units wait for under the real header are mostly Maths.h's, matrix.h's, Vector.h's and Quaternion.h's (reached
through AnimManager.h, CutsceneMgr.h, Renderer.h and the rest), then Streaming.h's, Vector2D.h's and Timer.h's.

**Two lists, measured the same way** on #3840's tree (827 out of place with the real header), with each unit's
definitions left as they are:
- **The real header less Timer.h:** 818. 9 units come out better (11 functions): credits.cpp, audiozones.cpp, Lines.cpp
  and worldscan.cpp go to 0, and WeaponEffects.cpp 3 to 1, taskallocator.cpp 7 to 5, Ped.cpp, PedIntelligence.cpp and
  osw.cpp 1 fewer each. 2 come out worse, Placeable.cpp 4 to 5 and Sprite.cpp 0 to 1. So the order evidence is against
  Timer.h's inlines being precompiled in the original.
- **Only the eight headers that don't reach Maths.h** (Timer.h, Clock.h, FileMgr.h, Draw.h, TxdStore.h, Streaming.h,
  shopping.h, tag.h): 1001. 47 units come out better and 89 worse: AEVehicleAudioEntity.cpp goes from 2 to 21,
  TxdStore.cpp from 0 to 10, fx.cpp from 0 to 11 and Placeable.cpp from 4 to 10. So many units' original order needs
  Maths.h's, Vector.h's and matrix.h's inlines to wait, as they do when those headers are precompiled.

**Try:** for a function held back with no callee of its file to wait for, look for an inline of the precompiled header's
closure it calls (`link7.py`'s view of the object: the inline copies emitted after the file's first own function). Such a
function can't be put in place by any definition order, and only the precompiled header's contents decide it, a global
setting that moves the count-fragile functions (2026-11-20-0421). To find which headers the original had in it, run
`reorder.py --dry-run` under `GTASA_PCH_FILE` with the candidate list on the units that came out worse, and compare the
best each list allows, rather than the counts above.

**Since (pchm, #3750, on dd502c04c):** after the reorders, an empty precompiled header still puts 17 units in the
original's order or within 2 of it (Matrix.cpp 12 to 2, the AnimBlend*.cpp files, credits.cpp, font.cpp, TxdLoad.cpp,
handy.cpp, Quaternion.cpp and more), with the same bytes and their `.bss` kept, and `link7.py --compare` goes from
206 to 168. 59 units get worse, so it would be a per-unit setting, not a global one: the unit list, the compile lines
and the `.bss` check are in
[11-25-0139 (empty header)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md).
