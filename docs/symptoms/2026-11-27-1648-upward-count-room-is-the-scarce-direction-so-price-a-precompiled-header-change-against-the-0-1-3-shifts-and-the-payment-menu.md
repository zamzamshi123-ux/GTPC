# Upward count room is the scarce direction, so price a precompiled-header change against the {0, -1, -3} shifts and the payment menu

Family: tools

**Symptom:** a backed change in a header the precompiled header reads (a body out of its class, a definition at its
DWARF place, a template member) adds symbols, and cwprobe says some count-fragile function breaks. After #4251's trade
and #4254's +1, Stats.cpp's 55a780 has no upward room at all (-8..+0) and Camera.cpp's 51a740 none (-12..+0, aud111
on b747ec54c), so the next symbol added anywhere in the `/Yu` stream needs a payment of its own.
[11-27-1301](2026-11-27-1301-pay-a-count-window-by-giving-back-an-earlier-prs-payment-declarations-first-price-with-il-dump-and-measure-the-room-the-trade-spends.md)
says why the direction is scarce (nearly every backed #3750 change adds symbols) and to give back earlier payments
first; this is what's left to pay with.

**Try:** check the change's net shift against the uniform shifts that keep every function, then pick from bank's menu
(zsrv's bank, #3750 7220478178, measured on 51f76f98a with crY2's cwprobe `--full`, 26 of 26 at shift 0; prices by
il-dump, `fm/bank/kit/price.py`; verdicts by cwpredict `--edit` and, marked T, try-func trials):

- **A uniform precompiled-header shift keeps all 22 cl 13 fragile functions only at 0, -1 or -3 (mod 64).** +1 or
  more needs a payment; -2 breaks train.cpp. A `.pch` edit shifts every `/Yu` unit alike, except where it sits ahead
  of a key early in the `.pch` (only CVector::CVector, Vector.h:11, for Camera's 51b850, and AESoundManager.h:209 for
  AEPoliceScanner's 4e6f60), where it's a split for that one function.
- **Class A, pure inventions PC and the DWARF and Android all lack, is empty.** header-pool's `drop` rows over every
  header the fragile units read are layout members (anonymous unions, bit-fields), enum tag names, handlingMgr.h's
  `HEADER_CONST`s (PC data) and operator new and delete (PC has `??2`/`??3`). rmd, #4202 and #4232 spent the rest.
- **Class B** (declarations our own PRs added as count payments; the DWARF or Android declares them, PC has nothing)
  and **class C** (declarations from the original chunk PRs with no PC trace) are all that's left, and every row rests
  on #3296's open question about removing DWARF-declared members (sum6 q6, sum8 B1): a removal moves our header away
  from the original's text.

| lot | class | price | verdict |
|-|-|-|-|
| Bike.h `CBike::RemoveOnBikeAnims(CPed *)` (#2559's payment) | B | -2 | T: keeps all; buys PCH +1 and +2 (Stats -4..+2, Camera -4..+3, ControllerConfig -4..+2, train -1..+4) |
| cheat.h ShowChaseStatCheat, FixCarCheat, DoDebugCheats (#3822) | B | -3 | T: keeps all; buys PCH +1 (Camera's +1 then binds) |
| ColPoint.h Set/GetLightingA; gamelogic.h FindNearestLegalDirection; door.h's three Ret* getters | B | -3 each | cwpredict: keep at 0 and with PCH +2; +1 breaks train |
| AESoundManager.h `CAESound::SetHeadroom`; CutsceneMgr.h `IntroTextIsActiveHack` | C | -2 each, PCH-wide | pays a PCH +1 or +2; alone, -2 breaks train |
| Pool.h's 7 CPool members (SavePool ... RemoveTempMem) | C | **15 per CPool instantiation** | Stats -75, ControllerConfig -60, Camera -90, PedGroup -105, train -120: not a uniform payment |
| big B piles: Camera.h -78, Pad.h -40, PostEffects.h -40, pathfind.h -25, Ped.h -22 ... | B | as listed | alone none keeps all; they split keys, so try-func each slice |

- **A template member's price depends on the unit.** CPool's seven declarations cost 15 symbols per instantiation, so
  a reader with five `CPool`s pays 75 and one with eight 120. tpl's whole DWARF Pool.h layout, priced +30 (aud107),
  needs pricing unit by unit before it's paired.
- **header-pool's model overprices** Camera.h's pile (104 against 78 measured) and pathfind.h's (38 against 25):
  measure with il-dump.
- **A pile that crosses a key is a split, not a payment.** Pad.h, text.h and font.h come after StatsDisplayList.h in
  Stats.cpp, so they split Stats' keys: five Pad.h declarations (T) give Stats DIFFERS at 0. cwpredict marks such
  units UNKNOWN (carctrl 430050, Camera 518500, ControllerConfig 52fe10), which means try-func, not DIFFERS.
- **A reorder adds no symbol but can still move a hole.** #4256's include moves moved Camera 518500's hole from
  +29..+35 to +37..+43 and TaskPolice's from +53 to +8 (TaskPolice -10..+32 → -31..+7).

So a precompiled-header change of +1 or +2 can be paid today with Bike.h's -2 or cheat.h's -3 (both B, both tried),
and nothing larger is safe without pairing lots and trying each: a static pairing for +30 exists on paper (pathfind.h
-25 with Ped.h -5), but cwpredict can't see the split units. Kit: zsrv's scratch `fm/bank/` (kit/rm.py, price.py,
menu.py, combo.py, cwmenu.py, trial.sh; prices.jsonl, cwmenu.txt, trial-*.log).
