# 2026-11-29: #3751 (inv) the five measured invented forms land as FAKEMATCH: Bmx, handy, Game, 2dEffect, AEAmbienceTrackManager; Vehicle's waits for a payment

**Asked (maintainer, cpo8's census #3751 7261370826):** the "ruling, invented form already measured" row: Bmx +
Vehicle, handy, Game, 2dEffect and AEAmbienceTrackManager, about 6,003 bytes and 10 copies on cpo8's tree. The user's standing approval
(2026-11-29) lets FAKEMATCH forms that put copies in place land tagged, each under its own cleanup issue. So: rebuild
each form on current main, measure it, and land it.

**Answer:** all five objects' forms land, in one PR, with a cleanup issue each: #4396-#4400. Vehicle's
GetHeightAboveRoad, which goes with Bmx in the census row, doesn't: its form works but costs a count symbol (below). Each object's copies come out in the
original's order. Copies go 170 → 161, own stays 0, and the bytes and `.bss` are unchanged. The LINK 7 image drops
5,907 bytes (patched 21,607 → 15,700).

## The forms

| object | form | issue | seq2 copies out | from |
|-|-|-|-|-|
| Bmx | FindWheelWidth and BlowUpCar declared in class, bodies at the end of Bmx.cpp | #4396 | 2 → 0 | nof (#3750 7253436349), rule R3 |
| handy | GETANIMHIERARCHYFROMATOMIC declared `inline` in handy.h, its body in handy.cpp after cbsCalcMeanBSphereCenterCB | #4397 | 1 → 0 | hdi's hA (#3750 7259109766) |
| Game | ShutDownForRestart and InitialiseWhenRestarting at Android's place; Drastic, TidyUpMemory, EmptyGameFunction and the CanSee pair in Android's order; three dead references | #4398 | 4 → 0 | tpl (#3750 7258887293) |
| 2dEffect | CEffectUserList's constructor declared in class, an `inline` body in 2dEffect.cpp ahead of CScripted2dEffects::Init | #4399 | 1 → 0 | sum14's lead (#3296 7252097236), re-fitted |
| AEAmbienceTrackManager | the constructor writes Reset's stores out instead of calling it | #4400 | 1 → 0 | sum14's lead (#3296 7252097236) |

**Vehicle, not landed.** GetHeightAboveRoad has Bmx's mechanism: an in-class virtual whose original place (6d63f0,
the end of CVehicle's vtable group) is an out-of-class parse place (vtx's f1, #3750 7250794051). Declared in class and
defined `inline` right after the class in Vehicle.h, it comes out in place (seq2 1 → 0, Vehicle.obj's 27 image
bytes), and the build matches. But it costs one symbol in Vehicle.h's count-fragile readers:
- carctrl 430050 goes -3..+2 → -3..+1;
- PedGroup 5f8180 goes -3..+1 → -3..+0, which leaves no room upward.

That's too much for 27 bytes, so it's left out and noted on #4396. It waits for a backed payment.

Game's three references are the smallest set for tpl's TI4 passes:
- `if (0) TidyUpMemory(false, false);` in Drastic;
- `if (0) CanSeeOutSideFromCurrArea();` in TidyUpMemory;
- `if (0) CGame::CanSeeOutSideFromCurrArea();` in EmptyGameFunction.

Shutdown stays last: the original has it after the vector instances, as ours already did.

**2dEffect needed a different place than the lead.** sum14's lead was "Flush's body ahead of the constructor". In
2DEffect.h that means the constructor defined `inline` after Flush's body. It no longer waits, but cl then writes it
right after Flush's copy, near the top of the object. That is still out of place, and it is worse: 2dEffect's image bytes
went 723 → 2,088. The original's place (6fa6d0, between Roadsign_GetPaletteIDFromFlags and Init) is a parse place in the
unit. Defined in 2dEffect.cpp ahead of Init, the copy lands there. 2dEffect.cpp is the only unit that constructs a
CEffectUserList (ms_userLists), so nothing else needs the body.

## Measured

On main 24baa5833 (after #4394 and #4395), with the same kit (seq2, `link7.py --compare`, `build.py --link-only --link7`
+ imgattr2.py against the patched exe, bssdump):

| | main | this branch |
|-|-|-|
| build | `matches` | `matches` |
| seq2 copies out of order | 170 in 52 objects | 161 in 47 objects |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact / patched) | 23,030 / 21,607 | 17,123 / 15,700 |
| `.text` in place | 0x426b29 (99.60%), 831 objects | 0x42812c (99.73%), 836 objects |
| `.bss` (bssdump) | | 0 of 473 objects differ from main's |

imgattr2 no longer lists any of the five objects. No object gained a copy out of place (s2diff: 9 fixed, 0 new).

**Count windows** (`count-windows.py --shifts -3:3`, every count-fragile function, on main and on this branch): every window
stays or gets wider; none narrows.
- Camera 51a740 goes -3..+2 → -3..+3 (handy.h);
- Stats 55a780 goes -3..+0 → -3..+3 (Bmx.h);
- the tight ones are unchanged: 4e6f60 -3..+0, 52fe10 -0..+3, 430050 -3..+2, 5f8180 -3..+1.

## Gates

On the final tree (main 24baa5833 + this branch), each one run on its own:
- build.py `matches`; gta_sa_original.exe sha256 starts 23343eaae1b8ec10, and gta_sa.exe equals config/gta_sa_patched.sha256;
- `try-func.py --all`: 0 failed;
- `build.py --nonmatching --link-only`: built;
- check-relocation.py: 0 bytes differ with no pointer to explain them;
- `link7.py --nonmatching --check`: exit 0;
- `gen-ide.py --check` and `check-build-tools.py`: exit 0;
- bssdump: 0 of 473 objects differ; the ld relink after LINK 7 `matches`.

Kit: `~/.cache/gtasa-maintainer/inv/` (run1.sh, gates.sh, order.py, and cpo8's seq2/imgattr2/bssdump).

