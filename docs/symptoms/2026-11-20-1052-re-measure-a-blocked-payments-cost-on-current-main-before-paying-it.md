# Re-measure a blocked payment's cost on current main before paying it

Family: tools

**Symptom:** a header change that libGTASA backs (an enum, a declaration) was left out because it shifted count-fragile
units, and an earlier pass wrote down what it would cost. You're about to pay that cost with backed declarations.

**Try:** measure the cost again on current main first. Include changes since then can move it. pay2/pay3 measured
AESoundManager.h's `AE_SOUND_*` enum as "+59..61 ahead of TheCamera in every unit". On main after #3545 and the realpch
work, pay5 (#3567) found that the enum alone moved only Camera's 51b850: AESoundManager.h now comes after `TheCamera`
in Camera.cpp, so only Camera's group after TheText shifted. The payment needed was +60 in that group, made with 35
DWARF-declared declarations (60 symbols) that no libGTASA unit defines, in Collision.h, garages.h, PostEffects.h,
TaskGoTo.h, Renderer.h, cranes.h, train.h, TaskCar.h, TaskSecondary.h and WaterLevel.h. Then measure every unit the
payment moves:

- sweep uniform shifts with `/FI` pads on top of the move, as count-windows does (`--flags "/D<move> /FI<pad>"`, about
  2 minutes for six units by 62 shifts);
- group the keys with the same delta across candidate declarations (`tab.py`), fit the one exact target (Camera +60),
  and keep the rest inside their windows (carctrl +37 left room for 1 more symbol; Init_overlay +66, EventHandler +13,
  train +7, the others +4).

Before using pay4's per-unit model (`model.py`), check that it still gives KEEP for every unit at base, and measure any
cell it marks UNK. aud5 (#3575) verified all 35 declarations, but found four of them, and the enum's own position,
placed against the DWARF's member order. Those are leads that need a full build and the fragile units.

Rooms written in source comments go stale the same way, with every header change that reaches the unit. aud15
(#3695) found Stats.cpp's note still giving #3676's room ("3 fewer ... 2 more") after #3685 and #3693 had brought it
to 0..0. When a comment gives a window, say which PR it was measured after, as Stats.cpp:49 does on dcbe32250 ("0..0 after
#3693's headers"), so a reader knows to re-measure on a later main.

**Naming the base (win, #3779).** win re-measured every count-window comment in src/ with crU's cwprobe `--full` and
`--full --own` on main 85dc4753c, and gave each one the same base: "crU's cwprobe on main 85dc4753c after #3777"
(AEPoliceScannerAudioEntity.cpp:1-4, cheat.h:159-162 (at e0e176ca8), roadblocks.h:40-43, FileLoader.h:126-128,
ControllerConfig.cpp:2-5, Init_overlay.cpp:1-5 (at e0e176ca8), Stats.cpp:48-54, EventHandler.cpp:3932-3940, PedGroup.cpp:7-11,
train.cpp:10-13, d3d9convrt.c:144-146). A base needs the tool, the commit and the last PR in it. The older numbers stay
in the comment as history, marked with what they were measured after. Stats.cpp:49 reads "0..0 after #3693's headers;
-1..+0 by crU's cwprobe on main 85dc4753c after #3777". Within a day, five of Camera.cpp's comments had gone stale
(:1-6, :95, :856, :1382, :2081 at b7eaa7033), because #3764 and then #3774's reorder had each moved its room. pay12
(#3786) restated them against b7eaa7033. A comment without a number ("blocked by count", Pad.cpp:545), or one
that lists a fragile set and no window (AnimManager.h:144-148 and Camera.h:413 list the old five functions, not the
24 of
[11-21-1049](2026-11-21-1049-a-sweep-of-every-unit-finds-24-count-fragile-functions-eight-of-them-new-and-the-release-order-model-picks-the-shifts.md)),
can't be checked by reading it. Price the change it waits for before trusting it.

**An open PR's room table is only good on its own merge base (aud22, #3798).** blk's #3792 matched on e0e176ca8,
with Stats at 0..0. After #3795's Pad.h declarations landed, the combo of blk's head and main
7da0de65e was 7 bytes off (Stats 55a780 3 bytes, Init_overlay 5bd830 4), though neither PR touched the other's files.
So re-run the combo build and cwprobe after every main move until the PR lands, and restate its rooms with the new
base. And attribute a room change by measuring the unit with and without the change on one base, not against an older
table: #3792's notes put gangwars' +12 to +10 down to cheat.h, but aud22 measured gangwars at -31..+10 with and without
#3792 on the same main. The move was pay12's script.h (#3786, gangwars.cpp:2).

How it ended (blk, cam2): cam2 (#3806) merged #3792 with main 7da0de65e into its branch, got the same two breaks
(Stats 55a780 3 bytes at 0x15a40f, Init_overlay 5bd830 4 bytes at 0x1bce21) and dropped the merge. blk then re-priced
on main 5d0a41a20: cheat.h's two enumerators are +2 in every unit that reads cheat.h, Stats keeps only at 0, 3-5, 7,
13-14 or 21 more and Init_overlay at 0, 2 or 16 and up, and cheat.h's only backed payments (ShowChaseStatCheat,
FixCarCheat, DoDebugCheats, +1 each) reach +3..+5, where Init_overlay breaks. So the enumerators went back to
Events.cpp's local enum, with that price in its note (Events.cpp:1007-1011 at 7d6acca58), and #3792 landed as Sprite.h's
float Set6Vertices2D declaration (0 at every key) and comments. A change that kept on the main it was measured on is a
lead again once main moves: merge the newest main and run the build and cwprobe again before it lands.

**A line cite in the docs is right only at a named base (aud21, #3789).** doc21 (#3782) cited streaming.cpp:3676 for
an `if` whose test is on 3677 on main 61ba247b6 and was on 3674 at inl's base: no commit has it on 3676. Cite
`file:line` with the commit you read it at, or re-read the line on current main as you write, the same rule as for a
room above. ControllerConfig.cpp:2541-2550 in the same file was right when written and moved with #3779, so an old
cite that's wrong now can still be history, not an error.
