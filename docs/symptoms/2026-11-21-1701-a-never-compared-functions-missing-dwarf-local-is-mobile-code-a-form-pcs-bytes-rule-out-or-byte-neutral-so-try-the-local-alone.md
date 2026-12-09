# A never-compared function's missing DWARF local is mobile code, a form PC's bytes rule out, or byte-neutral, so try the local alone

Family: locals

**Symptom:** a function that no sweep had spliced before
([11-21-1436](2026-11-21-1436-a-function-no-sweep-could-splice-is-invisible-to-every-re-sweeps-new-items-so-list-the-never-compared-ones-and-open-them-with-a-view-struct-prelude.md))
has been compared for the first time, and the DWARF sweep lists locals libGTASA has and ours lacks. Most of the
biggest are mobile-edited (CamControl, CPlayerInfo::Process, ProcessPlayerWeapon, ProcessCommands2600To2699). Each
missing local needs either a plain note under the #3296 rulings or a change, and a whole-statement trial of Android's
text can differ for a reason that has nothing to do with the local.

**Try:** put each site in one of three classes, reading both texts at the local's DWARF line (rvn2, #3716,
`~/.cache/gtasa-pc/fm/rvn2/kit/miss.py`):

- **ME:** the local belongs to code PC's matched function doesn't have: touch widgets, CHID, co-op, MobileSettings,
  mobile's shops and logs. Write an ME note; there's nothing to trial. For example, CamControl's zoom locals
  (Camera.cpp:11741, 12093), Process_Rocket's `vecTouch`/`fSensitivityX/Y` (Camera.cpp:2458),
  InitialiseControllerActionNameArray's `pszNames`/`ndx` (ControllerConfig.cpp:605), and one note at the end of
  ProcessCommands2600To2699's switch for about 40 widget, log and shop locals (script13.cpp:419). spl2 had called
  InitialiseControllerActionNameArray RV, but PC's `e_ControllerAction` has no widget actions, so it's ME.
- **RV:** PC has the code, and a trial of libGTASA's/Android's form with the local gives DIFFERS. Write an RV note
  naming what differs. ProcessPlayerWeapon's `WeaponType`: Android's local, read once after `pWeaponInfo`, changes
  6859a0's size (0x1900 against 0x1920 bytes, TaskPlayer.cpp:207). PlayerControlDucked's
  `TEST_PLAYER_BLEND_RUN_FROM_DUCK_SPEED` as a static is 93 bytes off (TaskPlayer.cpp:1162).
- **Byte-neutral:** the trial gives the same bytes. That's neither a note nor a change; it's a lead for the rows
  ([11-21-1700](2026-11-21-1700-identical-bytes-under-both-compilers-dont-back-a-text-and-a-compound-times-equals-has-one-column-where-x-equals-e-times-k-has-two.md)).
  Four of ProcessPlayerWeapon's six candidates were like this: `pHitPed` (DWARF 386), `pReloadAnim` (568), `dotProd`
  (858) and `nTargeting`. `nTargeting`'s test is mobile-edited too.

Before you write RV, try the local **alone**, with PC's statement shapes kept. In ProcessCommands2600To2699's
GET_RANDOM_CHAR_IN_AREA_OFFSET_NO_SAVE (script13.cpp:275), Android's whole form (a `CharPos` local, `vec += vec2`, bounds
from `vec`) differs by 15 bytes at +5bc. `CharPos` alone, with PC's `vec2 += vec` and `vec2` bounds, gives the same
bytes. So what PC's bytes rule out is Android's `+=` order, not the DWARF's local (DWARF 2267, no location): that's a
byte-neutral lead, not RV. A local Android declares and never uses isn't any of the three: it's a VL candidate
(CONTRIBUTING.md), as GetGxtStringOfCommandKeys' counts and CPlayerInfo::Process's `DropCoors`/`Delta` are.

**A scan that pairs DWARF functions with ours by name has to merge overloads (cmk2, #4098).** cmk2's scan of the
locals Camera.cpp's functions lack (`~/.cache/gtasa-pc/fm/cmk2/k/lack3.py`, from llvm-dwarfdump's subprograms) first
reported `curTime` and `t` missing from CCamera::ProcessShake, and `curTime` from ProcessVectorMoveLinear and
ProcessFOVLerp. All three were false. Each name has two overloads, such as `ProcessShake(float time)` and
`ProcessShake()` (Camera.cpp:5179, 6757), and the locals belong to the overload with no parameters, which declares
`curTime` and `t` (Camera.cpp:6759, 6762). The scan had compared them against the text of the other one. So pair by
the mangled name (`_ZN7CCamera12ProcessShakeEv` against `...Ef`), or merge every overload's DWARF locals and every
overload's text before you look for a name. Without the false ones, the list for the functions between gHandShaker
and persistantLampPostPosBirdy held the two locals #4098 then added (`bZoomIn`, `bustedDWFOV2`), mobile ones
(`bUsingMouseOrTouch`, `vecTouch`, `is2ndPlayer`, `vec`, `fBarHeight`, `send`), two whose forms change bytes
(`ForwardResult`, `SourceBeforeChange`) and BirdyCam's `distToAcceptLampPostsBirdy`, which comes after
persistantLampPostPosBirdy.
