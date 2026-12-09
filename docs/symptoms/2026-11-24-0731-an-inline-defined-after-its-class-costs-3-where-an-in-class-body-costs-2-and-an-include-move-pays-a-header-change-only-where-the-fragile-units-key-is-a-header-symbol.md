# An inline defined after its class costs 3 where an in-class body costs 2, and an include move pays a header change only where the fragile unit's key is a header symbol

Family: tools

**Symptom:** a header inline lives in a .cpp (a file-local copy, or a body moved out to pay a count), and its tag or
the maintainer's 2026-11-24 ruling says it belongs in its header: "inlines outside of their own .h are most likely
wrong and will impact counts in the normal build" ([CONTRIBUTING.md](../../CONTRIBUTING.md)). Moving it home renumbers
every unit that reads the header, and some count-fragile function breaks.

**Try:** there are two shapes of the same body, and two kinds of payment.

- **Out of the class, after it: +3. In the class: +2.** cam (#4054) put `CCamera::GetViewMatrix`'s body back in
  Camera.h (Camera.h:786, 1011-1017) and dropped the file-local copies in occlusion.cpp and Sprite.cpp, closing #3962.
  The in-class body costs +2 on every key after the declaration, and on cam's base that broke gangwars 443de0, Stats
  55a780 and ControllerConfig 52fe10. Keeping the in-class declaration and defining the body as `inline` right after
  the class costs +3, because the declaration (1) stays and the definition adds 3. crY2's `valid.py` got 22 of 22 keys
  right. At +3 every fragile function kept except 52fe10. The two shapes cost different counts, so when one unit's
  window has a hole at one of them, try the other. PC's out-of-line copy (70cdd0) still lands among Sprite.cpp's
  functions.
- **A unit whose keys split around the edited header: move the earlier header's include after it.** 52fe10's
  `TheText` key comes from text.h:108, which ControllerConfig.cpp read before Camera.h, so it stayed while the body's
  literals moved +3. With `TheText` held still by trial file-scope declarations (reverted), 52fe10 kept at moves of
  +5..+23, +43, +51, +63, 0 and +1, but not +3 or +4. Of twelve include positions tried, only text.h right after
  Camera.h kept it (ControllerConfig.cpp:14-17), so `TheText` moves with the rest. Android's file has text.h before
  Camera.h. aud43 judged the new order readable, as an include order is a declaration order, so it has a plain comment
  and no tag.
- **An include move pays only where the key is a header symbol.** inl (#4063) put `CEntity::GetCollisionProcessed`'s
  body back in the class in Entity.h (Entity.h:187), out of Ped.cpp (its copy 5de760 still matches), at +2 in every
  Entity.h reader. Only PedGroup's 5f8180 broke. Its key is `CTaskComplexSequence`'s constructor in TaskBasic.h, so
  moving one include across TaskBasic.h changes the key by that include's own symbols. Of 48 one-line include moves
  around TaskBasic.h, five kept 5f8180, and inl landed `#include "../RwStuff/VisibilityPlugins.h"` right after
  TaskBasic.h, with a plain comment (PedGroup.cpp:40-42 (at 0eb8c39fb)). Camera.cpp's keys for 51a740 (`gHCM`,
  `gHandShaker`) are in its own body, so no include order moves them. With Camera's joint keep set at {0..3, 53..63},
  only one +2 or +3 move fits there. That blocks the other misplaced inlines Camera.cpp reads, which inl tagged as
  #4061: Camera.h's four frustum getters in Entity.cpp (+8), `CWeaponInfo::IsThrowWeapon` in script9.cpp (+2: it would
  fit instead of GetCollisionProcessed, but not with it), `CPad::GetMsWheelForward`/`Backward` in Frontend.cpp (+4) and
  four `CPedIntelligence` getters (+8 together).

`cwprobe.py --shifts 0:0` over every fragile unit takes about 13 seconds, so each candidate move or payment can be
measured directly. Under the ruling these moves remove a tagged workaround, so a plain include order that pays one is
progress. Not every misplaced inline can go home: `RequestTxd` in Streaming.h is inlined into `CStreaming::RequestModel`
(4087e0), where the original calls its copy at 407100. That's code, not count, so #3258 stays. A header inline whose
body touches a file's statics also moves that file's `.bss`
([11-24-0731](2026-11-24-0731-header-inlines-that-touch-a-files-statics-first-put-them-last-of-its-plain-globals-so-zero-initialise-the-ones-the-original-has-after-them-and-a-matching-exe-doesnt-prove-the-order.md)).
Moving a body out of the class adds 1 plus one per parameter (GetViewMatrix has none, so +1; SetOrientation(float,
float, float) +4), and it can change which of the unit's functions wait
([11-24-2250 (cost)](2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md)). What other declarations cost is in
[11-22-1158](2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md).
