# 2026-11-23: #3750 (ord4) a fresh reorder sweep: 33 units in better order, 772 to 620 out of place

**Asked:** `reorder.py` over every unit with functions out of place (Camera.cpp aside, cam's), now that main has made
the templates plain, moved inline copies between units and changed Timer.h's accessors; apply what helps, and for each
unit still out of place say what holds it back.

**Counts** (`link7.py --compare`): on ecf8ab730, 823 of 11810 functions out of place in 146 of 470 objects. On this
branch, rebased on 9f8df2e9d (cam's #3921, 772 in 146), 620 in 139. `.text` objects laid out as the original's 661 to
665 of 880, `.rdata` by input section group 276 to 279 of 335, `.data` 216 of 217 and `.bss` 239 of 241 unchanged,
COMDATs from another object 3 of 16173 both times. No byte changes and both exes match.

**Sweep 1, reorder.py as it is** (`--time 120`, two at a time, smallest first, `--rounds 2` on the three that
improved): only Weapon.cpp 11 to 9, AEAudioHardwarePC.cpp 4 to 3 and Automobile.cpp 34 to 33. Every other unit's search
stops in a second or two. With `--verbose` the model already predicts the current count: *predicted N out of place,
0 groups moved*.

**Sweep 2, compiled instead of predicted** (scratch `csearch.py`): each function that is held, emitted away from its
slot or out of place goes to every slot, one compile each, and the best is kept. On the 28 smallest units (up to about
12 functions) it found nothing, so the model was right there. Lines.cpp and Route.cpp got no compiles at all, since every
move crossed a declaration.

**Sweep 3, cam's hoist** (maintainer's lead from #3921). Every non-function item between the first and last function
(classes, enums, `#define`s, externs, data definitions; directives other than `#define` stay) moves to just before the
first function, in its order. Then reorder.py runs on that text. A file is kept only if the compile gets better, so
a hoist that gains nothing is put back. cl lays data out in definition order wherever the functions fall, so the data
stays where it was (build.py `matches`). 29 units improved, among them Automobile.cpp 33 to 10, Vehicle.cpp 63 to 43
(41 after `--rounds 2`), TaskBasic.cpp 23 to 8, World.cpp 17 to 8, TaskAttack.cpp 52 to 40 and specialfx.cpp 13 to 8.
Count-fragile units (EventHandler.cpp 4c2610, train.cpp 6f8170, carctrl.cpp 430050, Init_overlay.cpp 5bd830,
AEPedSpeechAudioEntity.cpp 4e4840) were done with cam's `gen2.py` constraint. Only the items ahead of the fragile
function are hoisted, and every function keeps its side of it, so the set of symbols ahead of it doesn't change.
carctrl.cpp went 35 to 19 and train.cpp 2 to 1. The other three gained nothing. 430050 and 6f8170 still match in the
full link.

Guards: reorder.py's rename missed three renumbered statics (Automobile.cpp's RcbanditCheck1CarWheels, Bike.cpp's,
Floater.cpp's); build.py stopped on `?$S17@...` "isn't in a data section". cam's `apply.py` (HEAD's object against the
new one) found them; config/data has the new numbers. Collision.cpp's two came through reorder.py.

**Per unit** (before on ecf8ab730, after): Vehicle.cpp 63 to 41, TaskAttack.cpp 52 to 40, carctrl.cpp 35 to 19,
Automobile.cpp 34 to 10, Events.cpp 28 to 23, TaskBasic.cpp 23 to 8, TaskCollisionResponse.cpp 21 to 17, World.cpp 17
to 8, specialfx.cpp 13 to 8, player.cpp 13 to 12, Weapon.cpp 11 to 9, Collision.cpp 11 to 10, TaskPlayer.cpp 10 to 7,
TaskJumpFall.cpp 9 to 8, PlayerPed.cpp 8 to 6, PedGeometryAnalyser.cpp 8 to 5, pathfind.cpp 7 to 6, baimage.c 6 to 5,
StencilShadows.cpp 5 to 2, VehicleModelInfo.cpp 5 to 2, TaskPartner.cpp 4 to 3, PostEffects.cpp 4 to 1, Placeable.cpp
4 to 3, AEAudioHardwarePC.cpp 4 to 3, AEStreamingChannel.cpp 3 to 0, effectPipesD3D9.c 2 to 0, train.cpp 2 to 1,
Bike.cpp 2 to 1, script10.cpp 2 to 0, skind3d9generic.c 1 to 0, osw.cpp 1 to 0, Floater.cpp 1 to 0, 2dEffect.cpp 1 to 0.

**What holds the rest back** (139 objects), by kind:
- *A precompiled inline that arrives later than in the original's unit* (pch3): this covers most of the small units.
  Each held function comes out right after the copies of the maths, Vector, matrix or Timer inlines it calls. The
  compile search confirms that no order helps. Here is the inline each one waits for:
  - credits.cpp's Start: `CTimer::GetTimeInMilliseconds`;
  - Lines.cpp's RenderLineWithClipping: `CMaths::Sqrt`;
  - worldscan.cpp's ScanWorld: `Ceil`/`Floor`;
  - script3.cpp's ProcessCommands600To699 and roadblocks.cpp's GenerateRoadBlockPedsForCar: `CPlaceable::SetOrientation`;
  - restart.cpp's Initialise, Range3D.cpp's and Range2D.cpp's constructor and GetRandomPointInRange, audiozones.cpp's
    CAudioSphere and RegisterAudioBox, cutscenecamera.cpp's spline functions: Vector.h's and Vector2D.h's constructors
    and operators;
  - Quaternion.cpp's Get, Slerp and Set: Maths.h;
  - AEWeatherAudioEntity.cpp's UpdateParameters: `CPlaceable::GetPosition`, `Magnitude`;
  - VehicleAnimGroupData.cpp's GetGroup and ComputeAnimDoorOffsets: `CVector`'s constructor.

  The lead is what the original's unit had ahead of these calls. That's unit by unit, with backed includes only (the
  0530 symptom).
- *A unit's first `delete` of a class*: AEStreamThread.cpp's Stop waits for the track loader's scalar deleting
  destructor. The original has Stop in place but MainLoop and Initialise after it, so in the original's unit those two
  waited as well, for something ours doesn't have.
- *Class templates* (PC's own, so their waits are the original's too, unless the precompiled header instantiates one):
  Pools.cpp's and Dummy.cpp's `CPool` members, and TaskSeekEntity.cpp's `CTaskComplexSeekEntity<T>` (7). This is
  #3905's ground (`#pragma hdrstop`).
- *RenderWare's VC6 files:* batextur.c and palquant.c, where a callee moved above its caller changes the caller's code
  (try-func rejects it), plus bageomet.c 2 and baimage.c 5.
- *No better order even with the hoist* (reorder.py and a compile agree): Ped.cpp 21, PedIntelligence.cpp 16,
  TaskGangs.cpp 14, TaskGoTo.cpp 12, Population.cpp 12, Object.cpp 10, pickups.cpp 10, TaskFlee.cpp 8, Matrix.cpp 8
  (Maths.h), taskallocator.cpp 7, TaskCar.cpp 4, TaskCarAccessories.cpp 3, Entity.cpp 3, hud.cpp 3, streaming.cpp 3.
  By the model these are held functions. Matrix.cpp, TaskJumpFall.cpp and TaskPartner.cpp are pch3's "100 unused
  inlines" units, so this is the precompiled timing again.
- *The model doesn't fit:* WaterLevel.cpp (8 compiled, the model reads 1) and Events.cpp (the model predicts worse than
  what compiles).
- *Count-fragile, no order keeps the sides and gains:* EventHandler.cpp 5, Init_overlay.cpp 2,
  AEPedSpeechAudioEntity.cpp 5.
- *A tool gap:* script5.cpp (2). reorder.py's splitter finds no function in the file (cam's hoist stops with
  StopIteration), so reorder.py can't move anything there.

**Learned:**
- reorder.py's "no better order" mostly meant "blocked by a declaration". With the declarations among the functions
  hoisted, 31 of the units it had given up on came out better. With sweep 1's three, that's 152 functions.
- A compile-driven search over single moves doesn't find what the model misses on small units: the model's held set is
  right there, and the waits it calls intrinsic are what the compiles show.
- After a reorder, check the guards against HEAD's object (cam's `apply.py`), not only reorder.py's own rename: a
  hoisted text's first object already has the new numbering in some units.

**After rtl's #3923** (`reorder.py --hoist --keep-sides`, on 86faf452f, without this branch):
- Camera.cpp stays at 31 (`--rounds 2`, `--time 300`). Nothing is gathered ahead of 5816, the first fragile function,
  since #3921 already did it. 27 functions wait on their own. rtl's 29 came from #3921's parent.
- EventHandler.cpp 5, Init_overlay.cpp 2, AEPedSpeechAudioEntity.cpp 5, Ped.cpp 21, TaskGangs.cpp 14 and
  PedIntelligence.cpp 16: no better order, which agrees with sweep 3.
- A bug in the tool: when `--hoist` finds no better order it reports *no better order found*, but it leaves the
  gathered text in the file. That happened in Init_overlay.cpp, Ped.cpp, PedIntelligence.cpp and TaskGangs.cpp, and the
  files had to be checked out again. Until it's fixed, check `git status` after a `--hoist` run.

**Next:** the precompiled header's timing is behind most of what's left. That is #3905's `#pragma hdrstop` and the
what-came-ahead-of-the-call leads unit by unit. The tool also needs fixing: script5.cpp's splitter gap, and `--hoist`
leaving its text behind.
