# The original's inline copies and function-static guards show its emission passes, where link7 scores neither

Family: tools

**Symptom:** a unit's own functions are all in place (`link7.py --compare` 0), but a definition order or a class
layout is still in doubt. Or two orders score the same, and libGTASA's DWARF says one thing while the score says
another. link7 counts only a unit's own functions. It ignores the COMDAT copies of header inlines among them and the
function statics in `.data`/`.bss`, yet both come out in emission order.

**Try:** read them as evidence of the original's passes.

- **Copy placement** (aud74, gml). In the original's gamelogic.obj, `CAcquaintance::From` (441170) sits with the
  header inlines at the unit's head. `CPlaceable::GetHeading` (441db0), `??4CAcquaintance` (441dd0) and `??0CWeapon`
  (441e00) sit together after RestorePedsWeapons (441d30) and before IsPlayerAllowedToGoInThisDirection (441e10).
  Under cl 13's model, a header record that far down waited and came out at the start of a later pass. So
  `operator=` waited, which is what libGTASA's From-last class gives (PedType.h:146, after `operator=` at :121, R2 of
  [11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)).
  #4174's From-first puts `??4` at the head instead. gml's trial with libGTASA's gamelogic order and From last
  reproduced the original's layout, `??4` and `??0CWeapon` included, except for UpdateSkip (link7 +1). That trial is
  `~/.cache/gtasa-pc/fm/gml/trial-libord-fromlast.diff`. `fm/gml/kit/copyscore.py` scores own functions and copies
  together by LIS.
- **The head copies' order is the include order** (ups, #4186, open as this is written). The original's gamelogic head
  copies start `CSimpleTransform::GetHeading` (4410b0, Placeable.h), `CClock::GetGameClockMinutes` (4410c0),
  `CCamera::ResetCamShakeForce` (4410d0), then CPad's (4410e0 to 441110). So Placeable.h, reached through CCamera's
  base, was the first of gamelogic.cpp's own headers to leave a copy in its run. (This said "the first header with
  bodies that gamelogic.cpp parsed itself". The copies don't show that, and it isn't what holds the inline: in
  Radar.cpp, aud88 found bodies ahead of Placeable.h in a clang AST, and its inlines were held all the same, #4206.)
  `CPlaceable::GetHeading` calls the precompiled `CMaths::ATan2`, and at the head of the unit's own IL it is ahead of
  ATan2's `.pch` offset, so too little of the unit's own IL comes ahead of it
  ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md),
  [the offset gap](2026-11-26-1812-a-header-inline-waits-on-a-precompiled-one-by-the-units-il-offset-gap-not-because-its-header-is-the-first-with-bodies-so-measure-the-gap-before-moving-an-include.md)).
  So it waits, and UpdateSkip, its only out-of-line caller, waits with it. With Camera.h and Pad.h included first,
  gamelogic was 0 of 27 own and 5 of 46 with copies (main: 10), and link7 stayed at 42.
- **Static guards and statics are in emission order** (cam, #4175; cm2, #4181). A function's statics and `$S` guard
  land in `.bss`/`.data` in the order their functions come out, so config/data's addresses give the original's order.
  `CCam::Process_1rstPersonPedOnPC`'s statics at b6ffc4..b6ffe0, just ahead of Process_Editor's Speed at b6ffe4, put
  it after Process_1stPerson (DWARF 4779 < 4996 < 5248). CameraColDetAndReact's guard at b700e8, after PlaneCam3's,
  agreed with its late place. Score a unit's statics against config/data by n-LIS (aud72's `rd.py`/`lay.py`). Camera.obj
  went from .data 31 and .bss 17 out of order to 8 and 4 (#4175), then to 0 and 0 (#4181). When functions move, rename
  the `$S` guards in `config/data/Game/Core/Camera.csv` by scope (`fm/cam/fwd/kit/rename_guards.py`). With one guard
  per scope, the pairing is unambiguous (aud75: 14 guards, aud78: 8 renumbered). Scored against #4175's renamed
  config/data, the object from before the move mapped only 76 of its 89 `.bss` symbols, so the guard names in
  config/data have to move with the functions.
