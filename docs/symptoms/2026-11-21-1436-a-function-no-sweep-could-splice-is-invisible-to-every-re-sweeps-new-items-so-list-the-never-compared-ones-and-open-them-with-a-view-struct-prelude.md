# A function no sweep could splice is invisible to every re-sweep's new items, so list the never-compared ones and open them with a view-struct prelude

Family: tools

**Symptom:** a re-sweep against libGTASA reports no new items for a changed function, but that function has never
been compared at all. The splice of our body into Android's file failed to compile every time, and each sweep's
"NEW item" delta only counts what an earlier output already had. CTimeCycle::CalcColoursForPoint (5603d0) was like
this until rsw4 (#3705). Its body uses PC's file statics `oldWeather`/`newWeather` and a PC member, so it never
compiled in Android's TimeCycle.cpp. Its first comparison found three things, each the same bytes:

- the DWARF's name `Inter` (995, 1048) for our two `InterOld` locals;
- `TimeInt`/`TimeInt2` swapped to libGTASA's roles;
- the tunnel test as Android's `!(a || b || c)`, from row 1055's columns.

(TimeCycle.cpp:520-521, 590-591, 735, 771-778.)

**Try:** list what was never compared, then give each blocked function a comparison-only prelude block.

- **Coverage.** spl (`~/.cache/gtasa-pc/fm/spl/kit/cov.py`) joined rsw3's full-sweep outputs with p3d's libGTASA
  symbols (qualified name plus parameter count). Of 17042 functions, 10179 had been compared by both the DWARF and
  the line-diff sweeps. 664 that have a libGTASA counterpart had been compared by neither. Of those 664:
  - 356 fail to compile: 108 PC platform code and 248 game code;
  - 209 are implicit or compiler-generated on our side;
  - Android has no definition for 64;
  - Android's file doesn't compile for 18 (jpeg);
  - 17 have no symbol.

  `kit/pprobe.sh` prints every compile error of each one (`probe/errs.json`).
- **Per-function prelude blocks.** Put `#if defined(PRELUDE_FN_<addr>)` blocks in the prelude and pop them in a
  postlude, so nothing leaks into Android's later text. The narrow-scope rules are in
  [11-20-0306](2026-11-20-0306-a-prelude-shim-can-reach-only-our-body-our-file-or-one-function-and-our-definition-header-can-be-rewritten.md).
  Game.cpp's own `WantsToLoad` broke a sibling function until it was popped. The patterns that opened most of them:
  - **PC-only static members of an Android class:** a view struct derived from it, swapped in by a macro. That gives
    the PC-only statics without touching any member Android has (`fm/spl/blk-ae.h`):

    ```cpp
    struct PC_CHudView : CHud { static bool8 HelpMessageShown(); static char m_HelpMessageToPrint[400]; };
    #pragma push_macro("CHud")
    #define CHud PC_CHudView
    ```

    Declare its functions with parenthesised names (`static void (GxtStringCopy)(...)`) when the prelude already has
    function-like dispatch macros with those names.
  - **PC-only data members on an instance:** a view through the global
    (`#define TheCamera (*(PC_CCameraView *)&TheCamera)`), or an Android member of the same shape. CCam's
    `field_5c`..`68` are Android's `m_fCloseIn{Ped,Car}HeightOffset(Speed)`.
  - **PC file statics:** declare them in the block. rsw4's `kit4/prelude-tc.h` opens CalcColoursForPoint with
    `static short oldWeather, newWeather;` and `#define m_field3c m_PrefsLOD`.
  - **Mobile signatures:** a dispatch macro per function (`GetHorn()` to `GetHorn(false)`, `AddMessage` with 4
    arguments to 5). The generic v5 prelude's `PC_SetHelpMessage_4` passed PC's text as mobile's label argument. For
    PC's 4-argument calls it has to be `SetHelpMessage(NULL, (GxtChar *)(a0), a1, a2, a3, 0)`.

  spl opened 45 functions this way (174 KB, CamControl, CPlayerInfo::Process and five ProcessCommands blocks among
  them). Its per-function table is `fm/spl/opened.txt`.
- **Read the results as mobile first.** Most big functions that were never compared are mobile-edited: in CamControl,
  CPlayerInfo::Process and ProcessPlayerWeapon, the DWARF locals we lack are touch, widget, co-op or zoom code. Look
  first at a missing/extra pair where Android's text has the same statement shape as ours, and measure even those.
  In CTaskSimpleFight::ChooseAttackAI (TaskAttack.cpp:1281-1283) the DWARF has no `pTargetPed` local, and rows
  1666-1668 are Android's one wrapped condition. That form, put in our file, DIFFERS: cl reloads `m_pTargetEntity`
  after the out-of-line `CPed::GetWantedLevel` call. So nothing landed in spl itself. lds8 (#3709) then landed the
  leads that had DWARF or row backing, each the same bytes. Among them are RenderWater's statics,
  ADD_TO_OBJECT_VELOCITY's `XComponent`/`YComponent`/`ZComponent`, CCam's `m_fCloseIn*` names and CMenuManager's
  `bPauseWhenInWidescreen`. 619 functions are still unspliced, listed by cause in `fm/spl-result.txt`.

spl2 (#3712) opened 59 more of the 165 (`fm/spl2/opened2.txt`), with new prelude patterns:
- `#define char GxtChar` per function for 8-bit text bodies;
- a view through `FrontEndMenuManager` for PC's CMenuManager members;
- `#define field_20 (((PC_X *)this)->field_20)` for PC-only fields used unqualified in a member;
- a same-length global through the REWRITE file for PC static members (`CPad::bInvertLook4Pad`);
- `#define CReplay PC_CReplayView` for PC-only static functions.

106 are still unspliced. Two things in the kit to know:
- **Run the sweeps unsandboxed.** They use multiprocessing, and under the sandbox they die on a socket
  `PermissionError`. `probe.sh` alone works sandboxed.
- **A multi-line `#define` in a function body breaks the splice.** The splicer puts a `#line` inside the
  continuation. Use REWRITE to put the `#define` on the body's first line (AEVehicleAudioEntity's `AE_REVS_RATIO`).
  Android's own file has the same problem, so line-diff can't run on ProcessPlayerVehicleEngine; the DWARF sweep runs.

What the newly compared functions turned up is in
[11-21-1701](2026-11-21-1701-a-never-compared-functions-missing-dwarf-local-is-mobile-code-a-form-pcs-bytes-rule-out-or-byte-neutral-so-try-the-local-alone.md)
and [11-21-0117](2026-11-21-0117-a-tags-lever-can-stop-being-needed-after-unrelated-changes-so-remove-it-on-todays-main-before-looking-for-a-stand-in.md).

**The DWARF needs no splice (spl3, #3768).** Only line-diff needs our body to compile in Android's file. spl3's
`fm/spl3/dwl.py` reads libGTASA's DWARF by mangled name: it takes the symbols from `llvm-nm` and dumps every overload of
a qualified name with its parameters, locals, lexical blocks, constant values and decl lines, leaving inlined subtrees
out. That reaches what the splicer can't open: Android's in-class header inlines, operators (`CDate::operator<`),
mobile signatures and the 8-bit-text bodies. spl3 compared 57 of spl2's 106 unspliced functions that way by hand and
landed nine (GetDooorAngleOpenRatio's `f`, three text.cpp loaders, UpdateJoyButtonState's loop, AddRemap's `index`,
FrontendIdle's and AppEventHandler's `ViewWindow`). It has limits. A function with no out-of-line copy (PedAttractor's
`Compute*`, `IsRespondingToEvent`) gets the wrong address and dumps noise, and `GetSavedGameDateAndTime` dumps its
whole compile unit. loc (#3776) went further and compared the locals of every mapped function this way, with no splice
([11-21-0714](2026-11-21-0714-const-on-a-local-or-a-by-value-parameter-is-byte-neutral-under-cl-13-and-doesnt-change-the-decorated-name.md)).

**A compared function can drop out again without a word (rsw5).** A rename or a type change elsewhere can stop a
function's splice from compiling, and from then on every delta reports nothing new for it. Between rsw4 and rsw5, six
splices broke that way. The five `CCamera::ProcessObbeCinemaCamera*` broke when inv (#3711) renamed
`bObbeCinemaCamStarted` to libGTASA's `JustGoneIntoObbeCamera`, which Android names only in a comment.
`CEventLeaderEnteredCarAsDriver::AffectsPedGroup` broke on set's `GetTaskManager()`, our reference against Android's
pointer. So diff each run's set of compile errors against the last run's, and fix every new one with a prelude line or
a rewrite row before reading the run's "no new items". rsw5's fixes were `kit5/prelude-cam.h` (`static bool
JustGoneIntoObbeCamera;`) and two `GetTaskManager().` to `->` rewrite rows, and the six then showed 0 new items.
#3750's definition moves also lose every hunk-mapped rewrite row inside a moved definition, and `kit5/remap2.py`
re-points those rows by their offset in the definition. A tool can be caught by the moves too: after them,
`tools/line-diff.py` resolves `CMatrix::operator+=` (59adf0, Maths/Matrix.cpp:97) to `operator=`'s definition
(Maths/Matrix.cpp:604-610), so its splice fails.

**A rename or an operator can hide a function from one sweep (rsw6, #3803).** The DWARF sweep compares scopes only for
locals whose names agree, so a mismatch behind a different name is invisible until a rename to the DWARF's name makes it
compare, and the next re-sweep reports it as new. Read such an item as an old difference, not a regression of the
rename. After dwl's (#3788) `pCar` to `pVeh` in `CShadows::RenderExtraPlayerShadows` (707fa0), the DWARF's `pVeh` (4009)
sits in a block over the rest of the function, where ours is at function scope. After lds11's `pTaskUseGun` in
`CTaskComplexSeekEntityAiming::ControlSubTask` (694c70), libGTASA has three `pTaskUseGun` DIEs in blocks where ours has
one at function scope (lds12, #3799, has since landed those scopes). The operator mix-up above is in `find_definitions`
(tools/line-diff.py:182 at 7d6acca58), which takes any operator's definition for `X::operatorY` and never finds a free
operator (the first part of the name must be one token). rsw6's `fm/rsw6/kit/opfix.py` keeps only the definition whose
text between `::operator` and `(` is the wanted one and gives a free operator a one-token name for the lookup. With it,
`CMatrix::operator+=` compared again (ratio 1.0), and the free `operator*(CMatrix, CMatrix)` (59be30), `operator+`
(59bfa0) and `operator*(CMatrix, CVector)` (59c890) compared for the first time (1.0, no local items).
`tools/line-diff.py` itself is unchanged.

**Per-job shims (lds17, #3899).** lds17 opened the six functions rsw9's sweep couldn't compile with per-job shims. Each job had its own
`pre-<addr>.h` and `post-<addr>.h`, plus rewrite rows in one `rw.json`, in `~/.cache/gtasa-pc/fm/lds17/`. Some
patterns were new:

- **A macro the file redefines, pushed and popped round our body.** 900To999 (483bd0) and 1900To1999 (46b460) use
  the function-like `DEGTORAD`/`RADTODEG`. The prelude does `#pragma push_macro`, `#undef` and `#define`, and the
  postlude `#undef`s and `#pragma pop_macro`s, so Android's later text keeps its own definitions.
- **A PC-only member as an Android member of the same shape.** It is a load for a load. 900To999's
  `m_field5c`/`m_field5f` became Android's `bool8` `m_bEnteredViaGallery`/`m_bFakeEnteredViaGallery`.
- **PC's file statics and a PC header inline in the prelude.** `CHud::ReInitialise` and `GetRidOfAllHudMessages`
  (588880, 588a50) got the help-message state as `extern` globals of the same types (hud.h:144-146). The prelude for
  `RemoveLeastUsedModel` (40cfd0) defines Streaming.h's `RemoveTxd` inline.
- **Rewrite rows for a return type and a PC-only implicit conversion.**
  - StoreRealTimeShadow (707ca0) gets `void CShadows` to `bool CShadows` and `return;` to `return false;` (our lines
    674 and 679 at the time).
  - 1900To1999 gets `SetMatrix(&temp_matrix)` to `SetMatrix(CMatrix(&temp_matrix, false))` (1813, 1834).
  - DrawContollerScreenExtraText (57d8d0) gets `char *` to `GxtChar *` (821, 897).

  A call's column is its name's, so text added inside the argument list leaves the call's own row where it was.

Only StoreRealTimeShadow's comparison turned anything up. Its x line's bracket is contradicted by the rows, so it
became a #3818 tag
([11-23-0659](2026-11-23-0659-a-bracket-libgtasas-columns-can-see-is-evidence-not-class-ub-cl-13-ignored-it-at-twelve-sites-and-every-placement-must-be-tried.md)).
Each job's line-diff ratio, with Android's own ratio in brackets:

- StoreRealTimeShadow: 0.517 (1.0);
- the two CHud functions: 0.601 and 0.84 (both 1.0). Mobile reorganised the help messages.
- RemoveLeastUsedModel: 0.87 (1.0). PC's txd branch is PC's own.
