# 2026-11-27: #3751 (aeh) the audio headers out of the precompiled header, paid by Pool.h's DWARF layout

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools only. Try the
layout uil named and didn't build: the AE headers out of the `.pch`, with Vehicle.h including AEVehicleAudioEntity.h
after Physical.h, and any other reader the move disturbs re-ordered by backed evidence. Then find backed count
payments for the count-fragile functions that move. Land it if own functions stay at 18 (or fall), `.bss` order is
unchanged, the count windows hold, and copies out of order and the LINK 7 image difference improve; otherwise say
what blocks it.

**Answer:** the layout builds, matches, and improves the copies and `.text`, but the LINK 7 image as a whole gets
worse.
- **Vehicle.h's include doesn't matter. Events.h's order does.** carai.cpp doesn't reach the audio headers through
  Vehicle.h. It reaches them through Wanted.h's AEPoliceScannerAudioEntity.h: carai.cpp includes Wanted.h ahead of
  Events.h, and Events.h includes it ahead of Object.h, so both come before Physical.h and Placeable.h.
  - Events.h now includes Object.h ahead of Wanted.h, and carai.cpp includes Wanted.h after Events.h. carai's
    GetPosition callers are held again (5 → 0 out of place), and nothing else changes.
  - Moving Vehicle.h's and Ped.h's AE includes after Physical.h doesn't help carai, and Ped.h's move costs 118 own
    functions (World, PedIntelligence, TaskGoTo, TaskGangs...): trial A below.
- **The count payment is Pool.h's whole DWARF layout**, tpl's "not landed" trial B (#4254's journal), plus two
  smaller changes:
  - Losing AEWeatherAudioEntity.h costs the audio headers' readers 32 symbols. il-dump shows -32 at PedGroup's,
    Camera's four and EventHandler's keys.
  - Pool.h's bodies after the class at libGTASA's DWARF places add 29.
  - loadingscreen.h's `extern bool bLoadingScene;` adds 1. That's Android's declaration (loadingscreen.h:8), and
    PC's datum is `?bLoadingScene@@3_NA`.
  - Leaving out CutsceneMgr.h's IntroTextIsActiveHack takes 2. Android and the DWARF (:44) declare it, but nothing
    defines it and PC has no data for it.
  - Net: every unit ends 4 below main's numbers. count-windows.py shows all 19 count-fragile functions match at -4.
  - It has to be -4 exactly. PlayLoadedDialogue (4e6f60) needs -4 to -15, because its keys are in AESoundManager.h
    (between :162 and the end, found with pads). Those keys now come after the whole `.pch`, not inside it.
    PedGroup 5f8180 allows -4..+1 and train 6f8170 -4 or -2..+4.
  - The first payment tried, CLightFx::DrawQuad (30) and IntroTextIsActiveHack (2), fixes every function except
    4e6f60 (8 bytes). No `.pch` declaration PC lacks is left to make it -36.

## Numbers

On main 9f638205e. Each line is a full build and uil's measure.sh (cpo2's seq2, `link7.py --compare`,
`build.py --link-only --link7`):

| trial | build | copies out of order | own out of place | LINK 7 image (patched) |
|-|-|-|-|-|
| main 9f638205e | matches | 546 | 18 | 281,117 (277,426) |
| this branch | matches | **492** | 18 | 328,977 (326,672) |

On the older main e65ec1ae6 (568 copies, 18 own, 287,239):

| trial | build | copies | own | image |
|-|-|-|-|-|
| A: uil's h1 + Vehicle.h's and Ped.h's AE includes after Physical.h | 4 fragile flip | 559 | 136 | 531,195 |
| B: h1 + Events.h / carai.cpp | 4 fragile flip (51b120, 51b850, 55a780, 5f8180) | 536 | 18 | 339,325 |
| C: B + DrawQuad and IntroTextIsActiveHack out | 4e6f60 flips (8 bytes) | 536 | 18 | 338,526 |
| E: B + Pool.h + bLoadingScene + IntroTextIsActiveHack out | matches | 514 | 18 | 335,082 |

- **Own functions:** still 18, but a different 18. AECollisionAudioEntity's ReportWaterSplash,
  AEWeatherAudioEntity's UpdateParameters and FxSystem_c's destructor come right. AEDoor's and AEFrontend's
  AddAudioEvent and CAEVehicleAudioEntity's constructor go wrong. On main those three were held by precompiled CAESound
  and CAEAudioEntity bodies. Now they aren't held (AEDoor), or wait for the unit's own CAESound() copy (AEFrontend).
- **Copies** by object: AESoundManager 18 → 0, IplStore 24 → 19, entryexits 10 → 7, OctTree 3 → 0, Ped 10 → 8,
  PedAttractor 7 → 5, and AECollision, AEFire, AEGlobalWeapon, Fire, player, fxEmitter, fxSystem, stuntjump, Pools,
  Object and Task 1 → 0. No object gets worse.
- `.bss`: bssdump.py on every object gives the same order as main.
- **The LINK 7 image:** `.text` in place goes 0x3f2bcb → 0x3f5584 (+10,681 bytes), and its differing bytes
  256,568 → 250,808. `.rdata` goes 28,298 → 82,825, and `.data` (pointers into it) 1,787 → 2,291.
  - The `.rdata` loss is one shift. From EventHandler.obj's `.rdata` (85ba80) on, ours is 8 bytes past the original.
    EventHandler's `__real@3f400001` is at 85b9cc where the original has it at 85b900, and a double's alignment adds a
    pad.
  - On main, AEWeatherAudioEntity.obj's literals were in the wrong order, and they took the shift back 8 bytes later
    (862e80-863200). Now they're in the original's order: 1.75f, 1.0526f, the pad, 0.25, 0.0375f, 0.3563f, as at
    862e2c in the original. So the shift runs on to 875380.
  - Each object's own `.rdata` layout improves: symbols at their object's offset go 8,775 → 8,787 of 8,955. Only the
    absolute addresses get worse, at 7,404 → 3,023.
  - This is 11-27-0958's case: two wrong offsets that cancelled.

## What blocks landing

Only the criterion "the LINK 7 image difference improves". Copies (546 → 492), own functions (18), `.bss`, the count
windows and the bytes all meet the others. To make the image improve too, EventHandler.obj's `.rdata` order has to
be fixed first: `__real@3f400001` (EventHandler.cpp:71's 0.75000006f) sits ahead of the vtable group at 85b898 in
the original. That's the vtable-group layout 11-27-1648 tracks.

Not landed. The branch is `aeh-ae-headers-out-of-pch` (b3a13d48c on 9f638205e), pushed with no pull request, and
backed up in `~/.cache/gtasa-maintainer/aeh/` (E.patch, measure.sh, keys.sh, rdobj.py, padat.py and the other
scripts). Every gate passes on it:
- build.py `matches`, original 23343eaae1b8ec10, patched exe as config;
- `try-func.py --all` 0 failed;
- `--nonmatching --link-only` built;
- check-relocation 0 bytes differ with no pointer;
- `link7.py --nonmatching --check` 0;
- `gen-ide.py --check` 0;
- check-build-tools 0 problems.

Its count room is narrow: PedGroup 5f8180 is at its lower edge and train 6f8170 at its upper one, so the next change
there needs exactly 0.

## Leads

- AEDoorAudioEntity's AddAudioEvent comes after PlayDoorSound in the original. AEFrontend's AddAudioEvent comes
  before UpdateParameters with no CAESound() copy in the object. CAEVehicleAudioEntity's constructor is held until
  after ProcessPlayerGolfCart. All three are holds on main that the unit-parsed AE bodies don't give.
- `keys.sh` prints the key symbols of PedGroup, Stats, Camera, AEPoliceScanner and EventHandler in one run (il-dump,
  about 7 s each). Stats' `ConstructStatLine` declaration isn't its key: it's in Stats.h, ahead of the audio headers.
- `padat.py FILE LINE N` puts N declarations at a header line, for finding where a count-fragile function's keys are.
  4e6f60's are in AESoundManager.h after :162.
