# The splice test: one candidate at a time in Android's file, then code, rows and DWARF

Family: tools

**Symptom:** a form question the columns can't settle, as the function's whitespace is mixed or two spellings give the
same row: ternary against if/else, a wrapping `if` against an early return, one return against several, which helper
was called.

**Try:** put ONE candidate text of the function into Android's own file of the unit, compile it with r15c, and compare
it with libGTASA three ways: the code (funcdiff), the DWARF (`dwcmp --loclists --inlined --scopes`) and the rows
(`lines.py --obj` against the original's). Then the next candidate. vdep built it (#3457, kit `fm/vdep/`: var.py, acc.sh
with `-iquote` of the file's directory, rc.sh, dwa.sh); spl, spl2 and spl3 ran it over 15, 11 and 11 sites (#3461,
#3465, #3480). What decided:

- **Code.** More often than expected: Android's `if (a && b == false) return true; return false;` gives
  `CEventGunShot::TakesPriorityOver`'s 130 bytes exactly and our ternary return other code (tagged #3464, cl needs
  ours); a wrapping `if (x) { ... }` and an early return compile differently, and only the early return is exact in
  `CTrain::FindMaximumSpeedToStopAtStations`, which landed with both locals on the DWARF's one declaration line (1793),
  same cl bytes:

  ```cpp
  float MinDistToStation = 10000.0f, DistToStation;

  *pMaxSpeed = 50.0f;
  if (TrainType != TTYPE_MAIN)
      return false;
  ```
- **Rows.** An if/else's merged store has no row of its own, or sits on line 0; a ternary's store has a row at the `=`
  column apart from the condition's. Seven of #3450's ternary-to-if/else sites were backed that way
  (`CAEPedSpeechAudioEntity::Service` 656:6 holds the load, compare, `movne` and store at one column; the ternary
  splits them at +0:23 and +0:21). Row order decides arm order where code can't (#1691's `if (!fxTexture)` first).
- **Location lists.** `CTheScripts::Save`'s StackPointer has 1 range in libGTASA and in r15c's if/else, 2 with
  Android's ternary.
- **Scopes and locals.** Android's `if (couple) { ... }` gives PlaceCouple 6 scope differences, the early return none;
  an extra DWARF local in our splice contradicts our text even with identical code (#795's redValue, greenValue,
  blueValue in `CClothesBuilder::BlendTextures`).

What it can't see, each giving identical r15c code and DWARF: MAX/MIN operand order (with `-ffinite-math-only` either
order is one `vmax`: 4 sites), a dead local's computation (`Process_DW_PlaneCam3`'s `t`), folded always-true tests,
redundant stores, do-while(0) wrappers, code-less nested blocks and pointer against index spellings of one address
(#2303, #1751, #2672, #1082, #2832). Bracket and spacing questions stay column questions: the splice only re-measures
the column in Android's file (IsEntityBlockingTarget's `(radius * 0.5f)` gives 2193:26 where Android's text and a tight
`(radius*0.5f)` give the original's 25; tagged #3460, as cl needs a bracket).

**Indent the candidates with tabs, and compare absolute columns (lds9 #3723, sel #3732).** libGTASA's source is
tab-indented (a tab is one column), so a candidate spliced with tabs gives the original's columns exactly, not just its
code and line offsets, and the comparison can be rows plus columns. lds9's and sel's kits (`fm/lds9/kit/var.py`,
`fm/sel/kit/var.py`) write each candidate tab-indented into Android's file. FindSector's two overloads (libGTASA's 98
and 134 bytes) came out with every row and column of libGTASA's, and so did each of sel's eight if/else sites
([11-21-1958](2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md)).
Where a line's own whitespace is mixed
([11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md)),
the columns can't decide and the code, location lists and scopes have to.

**Splice the exact text you land, never Android's text with one change (aud34, #3959).** Android's other lines can hide
a difference in the bytes or in the lists. rck (#3935) backed `CVehicle::DoTailLightEffect`'s `colR = colG = colB =
0;` with a 712/712 splice, but that splice also kept two things of Android's that ours didn't have: `colG = 0; colB =
0;` in both light arms, and an else. aud34 spliced the landed text itself. Its lists match libGTASA's exactly. `colR`
is constant 0 from +0x1f2, `colG` and `colB` are `const_value 0`, and the DIE order is `colR`, `colG`, `colB`. But
its code is 0/712, because two `movs` swap at +0x236 (the fall-through's zeroes). aud34 then tried the two pieces
apart. The arm stores alone give 712/712, and so does an else with the three zeroes. An else with only `isLightOn =
false` gives 0/712. The arm stores are from Android's own passes (#835, #2337, #2359), not a PC-forms wave, so they
went in (Vehicle.cpp:6717-6731), with cl 13's bytes unchanged. The else stays out, because only a line count fits it
to libGTASA's rows (`colR = 96 ...` on 10806, the call on 10811), and that is the weakest evidence. The same re-splice
confirmed rck's `FxManager_c::FreeUpParticle`. The landed `if (...FreePrtFromSystem(pFxSys)) done = true;` gives 62/62
bytes and libGTASA's lists: `done` constant 0 over [+0x4,+0x10) and 1 over [+0x10,+0x3e), with `pFxSys` in the loop's
block. Range starts need a word-for-word splice too: objects from `tools/line-diff.py --keep` shift them by a few
bytes (cro3, #3966,
[11-23-1432](2026-11-23-1432-a-constant-initialiser-whose-range-libgtasa-starts-at-the-declaration-is-free-under-cl-13-unless-the-locals-address-escapes.md)).

**Splice the parent's text too, and bridge names around the function (spl, after #3960).** spl re-spliced the exact
landed text of every splice-backed change in #3935, #3944, #3951, #3954, #3956, #3957 and #3960, and spliced each PR's
parent text the same way. Comparing the two splices with libGTASA shows what the PR changed: the site's lists go from
DIFFERS to SAME, and no instruction diff region sits on the site's lines. Every site held on main. The one that
differed was rck's own DoTailLightEffect text, which #3959 had already fixed. Four things make this work (kit
`~/.cache/gtasa-pc/fm/spl/r23/kit/`, `splx.py` and README.txt):

- **Bridge a name Android's file lacks with a `#define`/`#undef` pair around the function, never by editing its body.**
  The body's columns then stay ours. Declarations of PC-only statics and helpers go before the function.
- **Where PC-only code can't compile in Android's file, splice the exact region instead.** In
  `CCam::Process_M16_1stPerson` the PC body's mouse and sniper code can't compile there, and in `CCam::Process`
  (526fc0) spl spliced only our declaration lines, keeping Android's `Multiplier` line, which PC has none of.
  libGTASA's `Length`, `SpeedX` and `SpeedY` (DIEs on 515 and 516) are 0 from +0x5a. The landed declarations give
  that, and the parent's didn't (Camera.cpp:9346-9348).
- **Where mobile or PC code elsewhere in the function makes the bytes differ, map libGTASA's offsets onto ours
  through the instruction alignment**, and judge the first constant range's start by the statement in front of it, not
  by its raw offset.
- **A list that comes out the same without the site's change doesn't back it.** `CTaskSimpleSwim::ProcessControlInput`'s
  `fReturnRate` gives libGTASA's list with and without `= 0.95f`, because the store is dead on PC and mobile edited
  the region. The initialiser rests on Android's own text, which no PC-forms wave touched (TaskPlayer.cpp:1663).

brc's prelude/postlude can be added the same way without moving any of the function's lines: cro4's `sx4.py` `#include`s
them on a blank line above the definition and on a new line after it (cro4, #3973, in
[11-23-1432](2026-11-23-1432-a-constant-initialiser-whose-range-libgtasa-starts-at-the-declaration-is-free-under-cl-13-unless-the-locals-address-escapes.md)).
spl's leads are in `~/.cache/gtasa-pc/fm/spl-result.txt`. Several have since been settled by lds20 (#3976). One it left
undetermined is `CEntity::SetupLighting`, whose call on `LightMult`'s declaration line is at :24 in libGTASA and :21 in
ours, which no token form found explains.

**The splice compiles Android's inlined callees, not ours (lds21, #4000).** A same-file callee that the spliced
function inlines comes from Android's file, so a local that exists only in Android's callee changes the caller's
location lists. `CPedType::LoadPedData`'s `nHates`, `nDislikes`, `nLikes` and `nRespects` switched register at
another point than libGTASA's (aud37's lead). Android's `GetPedFlag` is `uint32 flag = 0; if (nPedType <
PEDTYPE_LAST_PEDTYPE) flag = 1 << nPedType; return flag;` (its PedType.cpp:112-118), but libGTASA's abstract DIE for
the inlined `GetPedFlag` (PedType.cpp:336) has only the parameter `nPedType`, no `flag` (re-read). With PC's
`GetPedFlag` (`if (n < LAST) return 1 << n; return 0;`) in the splice, all four lists equal libGTASA's, so ours was
right and nothing changed. Before reading a caller's list difference, check the inlined callees' abstract DIEs for
locals Android's text adds, and splice our callee where they differ. lcl (#4008) walked libGTASA's DIEs through the
inlined_subroutine scopes (`~/.cache/gtasa-pc/fm/lcl/kit/inl.py`) to make sure each local it added was the function's
own. llx (#4013) found the same at the caller's end: `CDirectory::ReadDirFile` and `CPlayerInfo::KillPlayer` reproduce
libGTASA's lists only with Android's mobile callees and types (`ReadEndian`, `GxtChar`), so the caller's text has
nothing to change.

**Check what the kit actually spliced (aud40, rfc, aud41).** Two splice kits fall back to HEAD without saying so.
aud39's `splxf.py --ref file:PATH` uses PATH only when its basename equals the spliced source file's, and lds20's
`splx.py` takes `file:PATH@SRC` only when SRC is the `--pc` string. Otherwise both splice the committed text and still
print the `file:` ref in their header. aud40 (#4025) met it: its ProcessPlayerJet caveat ("Android's initialiser gives
the same list too") was HEAD spliced twice. rfc re-spliced every landed `--ref file:` site on main and found all 20
hold. The proper splices showed `float fStalledVolume = 0.0f;` and Android's two initialisers both start the list at
+0x10, where libGTASA's constant 0 starts at +0xe6 (re-read), so #3996's store form is better backed than #4025 said
(corrected on #4025). rfc's `~/.cache/gtasa-pc/fm/rfc/kit/splx2.py` (README.txt there) takes a `file:` ref under any
basename, errors on a missing file, a mismatched `@SRC` or a failed `git show`, and prints a `SPLICED-FROM` hash per
ref. Read that hash, not the header. Two more traps: `--ref HEAD` is the committed text, so an uncommitted candidate in
the worktree is never spliced; and splx/splxf splice only the function's body `{...}`, so a constructor's
mem-initializer list stays Android's (aud41, #4032). Use rsw12's whole-definition sweep for lists.

**Splice Android's own text too, before reading a residual as ours (acx, #4031).** Of the 184 functions in rsw12's
accessor and constant-range classes, Android's own definition removed the residual at only 11 accessor and 19
constant sites. The rest come out the same with Android's text, because Android's headers differ from libGTASA's
(rect.h's `DoesIntersect`, entity.h's accessors, general.h's int `GetRandomNumberInRange`). Only a residual that
Android's text removes is a lead for our text. And to check a same-file inline's copy in a caller, splice both
definitions: rnd's `WaterCreatureManager_c::Update` keeps an inlined-call residual until the spliced file has the new
`GetRandomWaterCreatureId` too (rnd's `kit/sweepx.py` with `QD=<Android include dir>`).
