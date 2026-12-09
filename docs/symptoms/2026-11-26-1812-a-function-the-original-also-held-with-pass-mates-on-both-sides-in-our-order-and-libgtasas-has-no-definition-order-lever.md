# A function the original also held, with pass-mates on both sides in our order and libGTASA's, has no definition-order lever

Family: tools

**Symptom:** `link7.py --compare` lists a function out of place, and it is late in the original too: it comes out in
one of the original's later passes. Nothing in our unit holds it (no forward call, no implicit member, no header
inline), so it comes out early in ours. Moving it, or its neighbours, doesn't help.

**Try:** read its pass-mates before trying orders (cen2, #4203; kit in zsrv's scratch `fm/cen2/kit`):
- `orun.py REPO UNIT` lists the unit's run in the original's address order, with each own function's and copy's
  emission index in our object, so the original's passes and their members can be read off.
- `mates.py FS.txt` prints each out-of-place function's neighbours in the original, with our definition line and
  libGTASA's (from fwd's `fwdscan.py`).
- `diag.py SOURCE OLD NEW ...` compiles the unit with text replaced and puts the file back. Removing a call shows which
  callee holds a function.

A held pass comes out in definition order
([11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md),
aud78). So if the function's pass-mates are defined on both sides of it, in our order and in libGTASA's, its
definition is already where the original's was. What held it in the original is something our text doesn't have, and no
definition order brings it back. pathfind's CheckGrid is bracketed in both (in libGTASA's lines, 2076 < 2208 <
2645), and so is Shutdown (5928 < 5970 < 6000). So are carctrl's two SteerAIBoat functions (CirclingPlayer at libGTASA's
10068, between 9972 and 10719, checked by hand by aud87, as `mates.py`'s regex drops five-digit libGTASA lines),
WaterLevel's two,
TaskAnims' and TaskBasic's. Shadows, AEWeather and TxdLoad are the last of their pass, bracketed on the left. glass's
Update and loadingscreen's StartFading are bracketed in our order only (libGTASA's order differs from PC's there), and
streaming's RemoveLeastUsedTxds has no libGTASA counterpart (aud87's nits on cen2's census).

Where the pass-mate is the one out of place, it's a lever, not the floor:
- TaskGoTo (#4203): AvoidEntity's CreateFirstSubTask needed libGTASA's :4171 *and* its pass-mate, AvoidOtherPed's
  ControlSubTask, at libGTASA's :3913. Either move alone left 1.
- Radar (#4205): cen2 counted AddBlipToLegendList among the held ones, but its own hold matches the original's, and it
  was out only because its pass-mate InitFrontEndMap was defined elsewhere (aud87). InitFrontEndMap moved between
  Shutdown and AddBlipToLegendList (libGTASA's :471, between :248 and :1410; the original's 585960), with
  CalculateCachedSinCos freed
  ([the offset gap](2026-11-26-1812-a-header-inline-waits-on-a-precompiled-one-by-the-units-il-offset-gap-not-because-its-header-is-the-first-with-bodies-so-measure-the-gap-before-moving-an-include.md)),
  took Radar from 2 to 0 (main's Radar.cpp:214-217).

**The floor after #4207.** #3750 is at 37 of 11736 out of place, in 26 objects. Taking cen2's census (39) and the two
Radar functions #4205 placed:
- 21 held in the original with nothing in ours holding them. Six of them are code-less (Range2D's and Range3D's
  DebugShowRange, pathfind's EmptyPathFindFunction and CheckGrid, PlayerPed's nullsub_409, AEPedSpeech's
  GetSexForSpecialPed, all 16 bytes). Only a body that compiles to nothing but refers to something held would explain
  them, and that would be dead code. libGTASA's DebugShowRange starts 24 lines after GetRandomPointInRange (libGTASA's
  Range2D.cpp :60 and :84, Range3D.cpp :49 and :74), which fits such a body.
- 5 waiting on a precompiled inline: AnimManager, Timer, font, loadingscreen's RenderSplash (no lever, by pcw's gaps)
  and AECollisionAudioEntity's ReportWaterSplash, which waits on Magnitude
  ([Magnitude's hold](2026-11-26-1812-the-original-held-cvector-magnitude-too-its-only-copy-4082c0-is-late-in-streamings-run-so-freeing-it-would-misplace-its-110-callers.md)).
- 6 waiting on an implicit or template member: replay's three (`CPlayerInfo::operator=`), fxSystem's
  (`~CAEFireAudioEntity`), TaskEmergencyServices' (CTaskSimpleAbseil's constructor) and Wanted's (`CPool<CPed>::GetSize`).
- 2 waiting on a header inline: StencilShadows' GetStencilShadowDistSq pair.
- 1 waiting on its own later function: Ped's CanBeDeleted.
- 2 naming artefacts: text.cpp's CKeyArray::Unload and CData::Unload, a config rename (the maintainer's).

AEPedSpeech's GetSexForSpecialPed is the one unexplained case. libGTASA defines it after GetSexFromModel (libGTASA's
:1879 < :1917). In that order GetSexFromModel waits on it (2 out). The original inlines it into GetSexFromModel, so its
body was ahead, and yet its own copy came out after.
