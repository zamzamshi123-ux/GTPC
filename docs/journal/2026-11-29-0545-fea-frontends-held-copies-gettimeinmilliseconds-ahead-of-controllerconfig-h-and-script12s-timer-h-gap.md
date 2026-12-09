# 2026-11-29: #3751 (fea) Frontend's held copies: GETTIMEINMILLISECONDS ahead of controllerconfig.h, and script12's Timer.h gap

**Asked (the maintainer, #3751):** Frontend.obj's held copies (GETTIMEINMILLISECONDS and CMousePointerStateHelper(),
about 5 KB of the LINK 7 image) and script12's (IsCamTrackScriptRunning, IsCamMoveScriptRunning). wp5 bounded them by
Timer.h's and Pad.h's `.pch` offsets, and Timer.h can't move later in the list (wp1, wp6, pchz). So measure each unit's
own IL ahead of those copies against what the original's placement implies, find what makes the gap, and fix it with
backed changes. Land an arbitrary include of the right size only as a FAKEMATCH, if it pays clearly. Also measure
Frontend.cpp and script12.cpp in EMPTY_PCH_UNITS (#4346), as numbers for the user.

**Answer:** Frontend's gap is Frontend.h's own order. It lands with two include lines tagged FAKEMATCH (#4361) and
#4262's tagged call moved into the constructor. No text of script12's own can close its gap. On main 783f68e7a (after #4359, #4362 and #4363):
- copies out of order (seq2) **194 → 193**, own functions out of place **4 = 4**;
- `.text` in place 0x4218fa → **0x422cce** (99.12% → 99.23%);
- LINK 7 image **47,867 → 42,551** bytes differ (patched **46,322 → 41,006**), -5,316. Frontend.obj's share goes
  5,062 (+251 ref) → 172;
- `.bss` the same in all 473 objects (bssdump), every function's bytes the same, the build `matches`, SecuROM refusals
  16 = 16.

The same change on 57c29bc18 (before #4359) gave the same -5,316 (63,687 → 58,371), 200 → 199 copies. The trials
below were measured there.

## Frontend: the gap

- The original's Frontend.obj has GETTIMEINMILLISECONDS's copy (574340) and CMousePointerStateHelper()'s (574330)
  after SmallMessageScreen (574010), ahead of CMenuManager() (574350) and Initialise: among the functions cl holds to
  the end of the unit. Nothing calls either copy (every call is inlined), so the copies' places are the only evidence.
- GETTIMEINMILLISECONDS inlines CTimer::GetCurrentTimeInPauseMode, at `.pch` 0xc02 (Timer.h is first in the list). In
  ours its body is at ex 0x1214 in Frontend.cpp, so it's in place, at the head. Ahead of it in Frontend.h are
  controllerconfig.h's records: windows.h's IsEqualGUID (0x41a), CControllerConfig() (0xf29) and the `??_H` it needs
  (0x1134). That's 0x612 too much IL. Android's controllerconfig.h has no windows.h; PC's needs dinput.h for
  DIJOYSTATE2.
- **Fix:** GETTIMEINMILLISECONDS defined right after Timer.h, ahead of controllerconfig.h. It's a definition order
  fitted to the original's layout (the 12:43Z ruling), with a comment (src/Game/FrontEnd/Frontend.h:8-18). It's then
  held, as in the original.
- **CMenuManager() at Android's place,** ahead of Initialise (Android's Frontend.cpp:80). It calls
  SetDefaultPreferences, defined later, so it's held too, and the held pass gives GETTIMEINMILLISECONDS, CMenuManager(),
  Initialise, in the original's order. Defined last, as before, it came out in pass 1, ahead of the held copy.

## Frontend: what the fix costs elsewhere (FAKEMATCH #4361)

Frontend.h's new order also holds GETTIMEINMILLISECONDS in Radar.cpp and Frontend_PC.cpp, and with it the functions
that inline it: Radar's DrawLegend and DrawYouAreHereSprite, Frontend_PC's DrawContollerScreenExtraText and
DisplayHelperText. That's own functions 9 → 13, and Radar's `.bss` changes (stage A: image 83,479). The original has all
four in place.
- Frontend_PC.cpp starts with Frontend.h in Android, as Frontend.cpp does. Radar.cpp has only Radar.h and hud.h ahead
  of it, which give little IL. So under one `.pch`, no order of Frontend.h holds Frontend.cpp's copy without holding
  theirs. The original's Radar.cpp and Frontend_PC.cpp had more IL of their own ahead of Frontend.h, and no text says
  what it was.
- Pad.h, which both files read already, is enough when it's moved ahead of Frontend.h. Right after Frontend.h or after
  Menus.h isn't enough. Each line is tagged `// FAKEMATCH (#4361)` (Radar.cpp:3-12, Frontend_PC.cpp:1-6). Radar's Pad.h
  was already placed by IL, for CalculateCachedSinCos; it now has to go one line earlier.

## Frontend: CMousePointerStateHelper()

An empty in-class body is held only by a reference to a body defined after it. Black boxes on cl 13 (scratch
`fea/t/u1-u4.cpp`, a `.pch` of 80 padding classes and a timer class):
- u1: an inline below its precompiled callee is held, and so is every caller that inlines it (B after C).
- u3: a constructor that needs a generated member constructor (R10) comes out after the held inline, not ahead of it.
- u4: `M() { Init(); }`, with Init in the class after it, is held, and comes out ahead of a held inline defined after
  the class.

So the original's constructor was held, most likely by a call. Init's copy (572d90) already needs a call that no text
has: #4262 tags `MousePointerStateHelper.Init();` in SetDefaultPreferences. That call moves into the constructor,
still tagged #4262 (src/Game/Core/Pad.h:51-55), so the one call explains both copies. It doesn't reach the original's
order: Pad.h's class is parsed after Frontend.h's GETTIMEINMILLISECONDS, so the held pass gives GETTIMEINMILLISECONDS,
then the constructor, the other way round from the original's. That's 32 bytes, against about 5 KB with the
constructor at the head.

Without it, CMousePointerStateHelper() stays at the head and pushes 572d90-574330 by 0x10. So the Frontend.h order alone
doesn't pay, and the constructor's call is needed for the 5 KB.

## Left in Frontend

- CRenderer::SetLodDistanceScale (572ea0) is a P copy at `.pch` 0x81ae. The original has it between EmptyFrontendFunction2
  and GetSlot, so text.h and Pad.h (ours 0xb4fb and up) were below 0x81ae, and GenericGameStorage.h above it. Ours has
  Camera.h, the audio headers and Vehicle.h's chain ahead of text.h, 0x32fd more. Not tried: it's a larger include move,
  and Camera.h's place is fixed by the `.bss` (Frontend.cpp:2).
- The helper's and GETTIMEINMILLISECONDS's swap above.

## script12: no unit lever

IsCamTrackScriptRunning (ex 0x4560) and IsCamMoveScriptRunning (0x45dc) inline CTimer::GetTimeInMilliseconds, the
`.pch`'s first record (0x454). The original holds both: they come out after std::swap, ahead of `??_G` and the held
ProcessCommands. So the original's script12 had them below GetTimeInMilliseconds's offset. Camera.h's bodies come after
Placeable.h's and CSimpleTransform's in any include order. Even with Camera.h first, the class has 0x3000 or more of
IL ahead of them. Camera.h includes Timer.h itself, so under the empty `.pch` the accessor comes first and nothing is
held. It's Timer.h's place for this unit, the same bound as AEStaticChannel_PC's (9,723), and Timer.h later is a "no"
(wp1, wp6, pchz). script12's other three copies (GetCutsceneOffset, GetNumTagged, DotProduct) are P copies. A trypar sweep of
its single include moves (6,484 variants) was stopped unfinished, past the 20-minute limit; it's left for a narrower
`--lines` run.

## EMPTY_PCH_UNITS, for the user

| build | copies | own | image (patched) | `.bss` | build |
|-|-|-|-|-|-|
| main 57c29bc18 | 200 | 9 | 63,687 (62,150) | - | matches |
| E1: Frontend.cpp and script12.cpp in EMPTY_PCH_UNITS | 200 | 9 | 63,576 (62,039) | same | matches |
| E2: this PR's Frontend.h, Pad.h and Frontend.cpp, with Frontend_PC.cpp and Radar.cpp in EMPTY_PCH_UNITS instead of the Pad.h lines | 199 | 9 | 57,675 (56,138) | same | **doesn't match**: Radar's `.rdata` at 866960 and four functions at 84f000-84f080 |
| this PR (E4), on 57c29bc18 | 199 | 9 | 58,371 (56,834) | same | matches |

- **E1 doesn't help.** Frontend.obj: copies 2 → 3 by seq2 (GETTIMEINMILLISECONDS isn't held under either), -93 image
  bytes. script12: 5 → 5, +1. Not worth a list entry.
- **E2:** Frontend_PC.cpp under the empty `.pch` gives the same as its Pad.h line (no Timer.h record to wait on). Radar.cpp
  under it changes its `.rdata` order, so the build stops matching. So the empty `.pch` would only replace the Frontend_PC
  half of #4361, and that needs the user's ruling.

## Count room

No header gets a symbol: Frontend.h's body moves, and Pad.h's constructor calls a member it already declares. The
count-fragile units reading Pad.h or Frontend.h (Camera, ControllerConfig, Init_overlay, Stats, StencilShadows,
streaming, train) match. `count-windows.py --shifts -2:2` on the narrow ones: ControllerConfig 52fe10 -0..+2 (as
before, the hole at -1), train 6f8170 and Init_overlay 5bd830 all five shifts.

## Kit

scratchpad/fea/, backed up to ~/.cache/gtasa-maintainer/fea/: `m.sh` (build, seq2, LINK 7 compare and image, imgattr,
bssdump), `ut.py` (a unit's emission order against the original's), `pcc.py`/`cc.py` and `t/` (the cl 13 black boxes),
`gkit/` (gng's gatherall and waits, retargeted), `tp/trypar.py`.
