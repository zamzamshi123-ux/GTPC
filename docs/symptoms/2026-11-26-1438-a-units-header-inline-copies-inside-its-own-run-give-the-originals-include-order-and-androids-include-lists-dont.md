# A unit's header-inline copies inside its own run give the original's include order, and Android's include lists don't

Family: tools

**Symptom:** a unit's own functions are in place under `link7.py --compare`, but its copies of header inlines aren't
(gml's copyscore counts own functions and copies together), or one of its functions waits on a header inline. Which
order did the original include its headers in? Android's include lists aren't the answer. inc tried Android's include
order in all 26 units that have an Android file (`fm/inc/kit/toand.py`). #3750 went from 42 to 60: Ped 1 to 12,
PlayerPed 1 to 5, TaskGoTo 1 to 3 and AECollision 1 to 2, with worse copies in Population, streaming and
TaskEmergencyServices. carctrl (42f3c0) and AEPedSpeech's static initialisers and `.rdata` stopped matching. Only
TaskCar's copies improved (22 to 18).

**Try:** read the include order off the original's copies, under cl 13's copy emission (inc, confirmed on AnimManager,
AECollision and Shadows):

- The head copies of inlines from a unit's own headers come out in IL order, which is parse order.
- Copies of precompiled inlines are merged in by `.pch` offset against the unit's own IL offsets
  ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
  In a `/Yu` unit whose own IL is short (AnimManager), the precompiled copies come out among the unit's own functions
  once its IL passes their offsets.

So the original's head copies give each own header's place against the unit's other own headers, and whether its IL
came before or after a given precompiled inline's offset.

**Only copies inside the unit's own run count** (aud80, inc). Use a copy only if its original address lies between the
neighbouring objects' own spans and LINK takes it from this unit, as the first object in link order that defines it.
config/matched's source column doesn't record LINK's choice. streaming has 14 copies in its own run that config
credits to other units, and carctrl has 9 (`fm/inc/kit/owncheck.py`). A header whose copies LINK takes from another
object can sit anywhere. In gamelogic, cheat.h's one copy (IsCheatActive) is another object's (407400), and messages.h
has no inline bodies. So the copies fix Camera.h ahead of Pad.h, and both ahead of text.h, carctrl.h and clothes.h,
but say nothing against cheat.h or messages.h. aud80's trial with both headers after messages.h gave the same exe,
link7 42, and gamelogic 0 of 27 and 5 of 46. A moved include is one placement the evidence allows, and its comment
should say that, not "the first header", as main's gamelogic.cpp:2-8 does.

Corrected (aud88, #4206): "the first header with inline bodies the unit parses itself" is wrong as a mechanism, not
only as evidence. Where a header comes in the parse doesn't hold its inlines. A header inline that calls a precompiled
inline waits while the unit's own IL ahead of it is shorter than the precompiled inline's `.pch` offset
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
In Radar.cpp, a clang AST found windows.h's, CControllerConfigManager's, CMenuManager's, `GETTIMEINMILLISECONDS`'s and
CHudColours' bodies ahead of Placeable.h, and its inlines were held all the same
([the offset gap](2026-11-26-1812-a-header-inline-waits-on-a-precompiled-one-by-the-units-il-offset-gap-not-because-its-header-is-the-first-with-bodies-so-measure-the-gap-before-moving-an-include.md)).

An include move with no copies in the unit's run is unbacked. #4190 put TaskBasic's WaterLevel.h and Shadows.h last,
for IsSunny/IsExtraSunny at 62f290/62f2d0. weather.h is precompiled, so those are `.pch` copies, and they still came
out first in ours. aud81's trial gave identical non-debug sections, and #4191 put the two headers back.

**What landed** (inc, #4190, #4191): include moves in 7 units, each comment citing the copy addresses. link7 stayed at 42,
and own plus copies went from 71 to 43: Ped 17 to 9, TaskCar 22 to 14, TaskGoTo 9 to 5, carctrl 6 to 3, Shadows 3 to 1,
Population 4 to 2 and TaskBasic 10 to 9. The same bytes. Shadows.cpp's collision headers now come after PtrList.h and
ahead of TimeCycle.h (main's Shadows.cpp:15-21). That frees a precompiled-inline hold: parsed earlier, ColTriangle.h's
GetNormalX and GetNormalY waited on the precompiled DecompressNormalFloat. Now they come out in place at 706c30 and
706c50. ups's gamelogic move (#4186, main's gamelogic.cpp:9-10) is the same method, and its UpdateSkip hold is in
[11-26-1001's copies](2026-11-26-1001-the-originals-inline-copies-and-function-static-guards-show-its-emission-passes-where-link7-scores-neither.md).

**Where include order isn't the cause** (measured, not landed):

- TaskEmergencyServices: TaskAnims.h after TaskCar.h, where the copies put CTaskSimpleAbseil's, took it from 1 to 12.
  The Abseil copies stayed late and 11 more functions were held.
- PlayerPed: Events.h is already first, but its own includes bring TaskAttack.h ahead of its event classes. The
  original has the Events.h copies first, so the difference is inside a header.
- pathfind: the copies differ only inside pathfind.h's declaration order.
- The `.pch`-wait units (AnimManager, Timer, font, loadingscreen): an include move can't add IL ahead of the held
  function.

**Twins can fake a hold.** twins.py lists byte-identical twins of out-of-place functions. text.cpp's 2 come from four
identical, unreferenced 0x30-byte functions at 69f510, 69f640, 69ffa0 and 69ffd0. Our compile puts the Unloads at the
first two slots and the destructors at the last two, the reverse of config's names, so text.cpp would go to 0 with a
rename. That is a config change, left to the maintainer.

Kits: `fm/inc/kit` (copyhdr.py, npord.py, pvsu.py, twins.py, toand.py, mv.py, meas.sh), `fm/ups/kit/incorder.py`,
`fm/gml/kit/copyscore.py`.
