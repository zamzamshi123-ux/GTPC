# 2026-11-29: #3751 (cwe) GenPointInTriangle after CPPTriPlantBuffer; Camera's Syphon move and Ped.h's include are count-blocked

**Asked (maintainer, cpo8's packages #3751 7261371120):** WP-C, Camera.cpp's Process_SpecialFixedForSyphon in libGTASA's
place with a backed count payment for 51b850; WP-E, the own-header singles in EventHandler.cpp, PC_GrassRenderer.cpp and
TaskAttack.cpp, by hold rules and definition order.

**Answer:** one row lands (PC_GrassRenderer). Camera's move has a measured payment window and no backed payment that
fills it. EventHandler's two AnimBlendAssociation.h copies have a backed form (Ped.h without that include, as Android's
and libGTASA's DWARF Ped.h are), and it's blocked by ControllerConfig's 52fe10. ClearTaskEventResponse and TaskAttack's
SetBoundOffset have no lever found.

## Landed: PC_GrassRenderer.h

The original's run is CPPTriPlantBuffer's SetPlantModelsSet and GetPlantModelsSet (5daae0, 5daaf0), then
CGrassRenderer::GenPointInTriangle (5dab00). Ours had GenPointInTriangle's body in CGrassRenderer's class, so its copy
came first. Android's PC_GrassRenderer.h declares it in the class and defines it `inline` after CPPTriPlantBuffer's
class; with that form the copy comes out third, in place (unit compile, then the full build). Defined right after
CGrassRenderer's class instead, it still comes first. libGTASA's DWARF gives the body PC_GrassRenderer.h:63 and the two
accessors :127/:128, which would put it ahead, so the evidence is Android's text; the comment says so.

| main 24baa5833 → this branch | copies out of order (seq2) | LINK 7 image, bytes differ: compact / patched | `.text` in place |
|-|-|-|-|
| measured | 170 → **169** (PC_GrassRenderer.obj 1 → 0) | 23,030 / 21,607 → **22,873 / 21,450** | 0x426b29 → 0x426bbd; objects laid out 831 → 832 |

The same: the bytes (build `matches`, relink `matches`), bssdump (identical), `.rdata`, `.data`, own 0. Readers of
PC_GrassRenderer.h are Game, Init_overlay, PC_PlantsMgr and PC_PlantsMgr_overlay; the one count-fragile function among
them, Init_overlay's 5bd830, matches at -2..+2 (`count-windows.py --shifts -2:2`).

## Not landed

- **Camera.cpp, Process_SpecialFixedForSyphon after IsTimeToExitThisDWCineyCamMode:** the move puts all three held
  copies in place in a unit compile (`CCam()` 517730, `CHandShaker()` 517740, `CIdleCam()` 517760 come right after
  Syphon at 517500, as the original's; Camera.obj's run 135 → 132 in unit.py's count). Syphon's body is 21 symbols
  (117957-117978 in il-dump), and the move takes them from ahead of "BUSTED", gHCM and persistantLampPostPosBirdy
  (119160 → 119139, 121165 → 121144, 121510 → 121489; gHandShaker 117536 and TheCamera/TheText stay). 51a740 and 51b850
  differ. Probing k `extern int` declarations at Syphon's old place (scratch only) maps the payment window: k = 16..26
  keeps all four fragile functions (518500, 51a740, 51b120, 51b850); 14 and below breaks 51a740 and 51b850, 28 and above
  518500 and 51a740. Every symbol between gHandShaker and gHCM works the same, so the payment can be anywhere from
  Camera.cpp:117 to :7413.
  - Backed candidates there: none at file scope (every top-level declaration of Android's Camera.cpp is in ours but
    `CPad *currentPad = CPad::GetPad(0);`, a dynamic initialiser PC doesn't have). libGTASA's DWARF locals that ours
    lacks, in every function of that span (locals.py against each body): `send` in SetCameraUpForMirror and
    RestoreCameraAfterMirror (const, 1 and 0), DrawBordersForWideScreen's `fBarHeight`, RotCamIfInFrontCar's
    `ForwardResult`, Process_Cam_TwoPlayer_InCarAndShooting's `is2ndPlayer` and `vec`, IsTargetValid's `pPed`
    (abstract only): 7 at most. M16_1stPerson's `bUsingMouseOrTouch`/`vecTouch` are mobile. So 7 < 16: blocked.
  - Android's Camera.cpp includes no header ours doesn't reach, other than mobile ones and the `.pch`'s.
- **EventHandler.cpp, IsFlagSet and GetBlendDelta (4b84e0, 4b84f0):** they're AnimBlendAssociation.h's, and ours reads
  that header first through Ped.h, ahead of Placeable.h and Events.h. Android's Ped.h and libGTASA's DWARF Ped.h don't
  include it (Ped.h only needs the class by pointer). With `class CAnimBlendAssociation;` in its place, plus the include
  in replay.cpp just ahead of CivilianPed.h (where it reached the header through Ped.h before; the only unit that
  didn't compile), the full build gives copies 173 → 170 on 885bdceef's tree (EventHandler 3 → 1, with GrassRenderer's
  1 → 0) and nothing worse, but ControllerConfig.cpp's 52fe10 differs: it reads Ped.h through PlayerPed.h and never
  includes AnimBlendAssociation.h itself, so its key moves by -299 (79910 → 79611, +21 mod 64) where its window is
  -0..+2. A payment would be 19-21 symbols fewer or 43-45 more ahead of the key; libGTASA's DWARF has 3 locals ours
  lacks there (InitDefaultControlConfiguration's `ndx`, the two `key`s), and Android's ControllerConfig.cpp includes
  nothing ours doesn't. Blocked; every other count-fragile function kept its bytes.
- **EventHandler.cpp, CPedIntelligence::ClearTaskEventResponse (4b8610):** the original's copies follow our
  PedIntelligence.h order but for this one, which waits until after GetTaskSecondarySay. Its body calls the out-of-line
  CTaskManager::ClearTaskEventResponse, Android's body is the same and libGTASA defines it at :1325, between
  AddTaskDefault and GetTaskPhysResponse, as ours. No hold in reach of this unit's text.
- **TaskAttack.cpp, CBoundingBox::SetBoundOffset (61c1a0):** the original has it after WeaponInfo.h's copies and before
  TaskAttack.h's. Ours reads ColModel.h first through PedGroup.h → PedAttractor.h → Entity.h, ahead of TaskAttack.h,
  and the body is Android's. No include line or definition in TaskAttack.cpp reaches it; a ColModel.h body held by the
  `.pch` in the original would fit, which is a `.pch` content question (pcl's).

## Learned

- `pkill -f PATTERN` in a Bash call matches that call's own shell (exit 144): kill by pid, after checking its cwd.
- A Bash call whose text contains "git" anywhere, even in `isdigit`, is refused in an isolated worktree when it also
  edits files: keep such Python in a script file.

Kit: `~/.cache/gtasa-maintainer/cwe/` (run1.sh with imgattr2's REF fixed to build/gta_sa.exe, probe.sh for count
windows by k declarations at one place, misslocals.py for DWARF locals missing from a file's bodies).
