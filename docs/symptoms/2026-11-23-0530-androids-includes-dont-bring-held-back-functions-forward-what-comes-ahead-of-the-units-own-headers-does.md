# Android's includes don't bring held-back functions forward; what comes ahead of the unit's own headers does

Family: tools

**Symptom:** a function held back for a precompiled inline (docs/symptoms/2026-11-23-0222-*) stays held when the unit
is given the includes Android's file has and ours lacks. pch3 found credits.cpp comes out in the original's order with
General.h, Pad.h or handy.h added, so the lead was that the original's units had more includes of their own. On
078818b57 (828 functions out of place in 141 of the game's cl 13 units, inc's scratch sweep):

- Android's direct includes that ours lacks (53 units), with libGTASA's DWARF line-table headers for the same compile
  unit (70), with the includes Android's copies of the unit's headers have (97 units) and with 14 stand-in classes
  replaced by their real header: only osw.cpp (3 to 2, Ped.h, which the DWARF names) and script5.cpp move.
- script5.cpp's 2 to 0 is AudioEngine.h, and it isn't its IL: AudioEngine.h reaches handlingMgr.h (through
  AEVehicleAudioEntity.h) ahead of Camera.h, and the file's `.bss` then has `_MIN_HORIZONTAL_ACCEL` after
  handlingMgr.h's constants, not first as the original (84ad20). After ModelInfo.h, where the `.bss` stays, it gains
  nothing.
- All of Android's header-level includes at once in our headers (112 lines in 53 headers outside the precompiled
  header): TaskPartner.cpp 4 to 0, TaskCar.cpp 4 to 10, TaskCarUtils.cpp 2 to 6, TaskCarAccessories.cpp 3 to 4.
- The same headers given *ahead of the unit's own includes* move many units: Collision.cpp 11 to 6 (Ped.h, TaskCar.h
  or TaskAnims.h alone does it), player.cpp 13 to 2, TaskGangs.cpp 14 to 7, TaskBasic.cpp 23 to 18, TaskJumpFall.cpp
  9 to 4, roadblocks.cpp 1 to 0; Ped.cpp 21 to 26 and TaskCarAccessories.cpp 3 to 15. Of the 91 units that compile,
  19 have their `.bss` moved; the other 72 come out 47 functions better and 15 worse.

**Why** (what fits all of it, not traced inside cl): the amount of the unit's own IL isn't what a held function waits
on. It waits while an inline of the unit's own
headers that it calls (ColModel.h's, Ped.h's) calls a precompiled inline whose place in the precompiled header's IL its
own place in the unit's IL hasn't reached. IL that comes after those headers is too late, so includes added after the
unit's own do nothing however large; IL ahead of them brings them forward. Unused inline functions (scratch `/FI`, ahead
of everything): user.cpp 2 to 0 at 80 four-statement functions or 100 one-accessor classes, Matrix.cpp 8 to 2,
TaskPartner.cpp 4 to 0 and TaskJumpFall.cpp 9 to 2 only at 300 classes. Pad.h's 66 accessors after the unit's own
includes do nothing for TaskPartner.cpp.

**Try:** for a unit's held functions, what matters is what the original parsed ahead of the headers whose inlines they
call, which Android's include lists don't show: our units' include orders are already Android's (Collision.cpp's is
Android's line for line). A header moved to the top of a unit is invented, and moves the `.bss` of the units with
dynamically initialised header constants. Check every include trial's `.bss` order as well as its count: script5.cpp's
looked like a gain until the order was compared.

**An Android include the unit doesn't need can still free a waiter, at the right place (ordz, #4101).** ordz added
Android's includes that our units lacked, on 65 units with one to three functions out of place. Two moved:

- In AudioEngine.cpp, Android's AEStreamingChannel.h and Physical.h right after Camera.h, ahead of AudioEngine.h
  (AudioEngine.cpp:6-8), put `CAudioEngine::~CAudioEngine` in the original's place. No other position worked.
- In font.cpp, Android's text.h after messages.h (font.cpp:16-18) did the same for ParseToken.

Neither unit uses anything from the header it gained. What the include adds is the unit's own IL ahead of the header
whose inline the held function waits on, as above. So an Android include is worth trying even when nothing in the unit
needs it, but only ahead of the unit's own headers, one position at a time. Across the other units, `reorder.py
--rounds 2`, all of Android's missing includes (28 units) and 166 trials removing includes Android lacks found nothing
more (link7.py `--compare`: 294 to 292 out of place). The search and the three units whose functions are Android's
separate objects are in
[11-24-2256 (objects)](2026-11-24-2256-a-held-function-android-defines-in-a-file-of-its-own-that-sits-where-that-files-object-would-sort-is-a-separate-object-so-no-order-or-include-in-its-unit-frees-it.md).

Android's place isn't always the one that works (aud53, #4107). font.cpp's text.h is where Android has it, right
after messages.h (Android's lines 15-16). In AudioEngine.cpp, Physical.h is right after Camera.h as in Android
(Android's 17-18), but Android has AEStreamingChannel.h after AudioEngine.h, after AESoundManager.h (its line 12).
There, with Physical.h after Camera.h, AudioEngine.cpp has 2 of 85 out of place, and so does either include alone.
Only both together ahead of AudioEngine.h give 1. #4107 made the comment say so (AudioEngine.cpp:4-5).