# 2026-11-28: #3751 (cpo3) census after #4288's audio layout, and VehicleModelInfo.h out of Vehicle.h

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools only. Take a fresh census
of the copies out of order on main after #4288 (492 copies, 18 own functions), per cause, object and holder, re-check
pchc's and pch7's precompiled-copy bounds now that the audio headers are out of the `.pch`, fix the biggest unclaimed
causes with backed changes that cost the tight count windows nothing, and say what needs the maintainer.

**Answer:**
- **Landed: VehicleModelInfo.h out of Vehicle.h, include lines only.** The bytes are the same. 8 objects are better
  and none worse.

  | main | copies out of order | own functions out of place | LINK 7 image, bytes differ (patched) |
  |-|-|-|-|
  | cab4ae61a | 492 → **479** | 18 = 18 | 328,977 → **328,152** (326,672 → 325,844) |
  | 5dbcad871 (with #4290 and #4292), rebased | 490 → **477** | 18 = 18 | 318,787 → **317,962** (316,749 → 315,921) |
- **The precompiled class shrinks and keeps its shape.** pch7's bounds go from 330 copies with a record to 283: the 48
  that left are AESoundManager.h's 45, AEAudioEntity.h's 2 and AEWeatherAudioEntity.h's 1, which aren't precompiled any
  more. In the rest, ok 72 → 83, late 103 → 96, early 107 → 104. The direction is pchc's: Streaming.h (30 early) and
  Timer.h (11) want later places, and Vector.h, Quaternion.h, Rect.h, Vector2D.h and the AnimBlend headers earlier ones.
- The census is below. Of the 479, 188 are unclaimed, and the biggest group in them is streaming.obj's 26.

## VehicleModelInfo.h

The original's copies show the header was parsed after Vehicle.h, never inside it:
- Vehicle.obj: Vehicle.h's GetBodyDirtLevelUInt8, then TimeCycle.h's GetSunCore*, then CVehicleModelInfo's
  GetRemapTxdIndex and GetComponentsUsed (6d0ac0), then Trailer.h;
- Automobile.obj: after Events.h's, door.h's and Vehicle.h's copies;
- carai.obj: after TaskPolice.h's (41bf00), the last of its headers;
- garages.obj after garages.h, script9 and script10 after TaskBasic.h, script12 after Events.h's closure, Camera after
  Automobile.h.

Ours had them where Vehicle.h's line 11 put them, ahead of WeaponInfo.h, handlingMgr.h and the class. Vehicle.h needs
nothing from it (`m_vehicleType` is an `int32`, as in libGTASA's DWARF), so:
- Vehicle.h no longer includes it, with a comment where it was. Android's Vehicle.h does include it (its :12), so the
  original's copy order is the evidence, as for inc's include lines (#4256).
- The 54 units that use it without including it now include it, right after the include that first brings in
  Vehicle.h. That's where they parsed it before, so each one's numbering after that point is the same.
- In six units the include goes where the original's copies say, found with a scratch sweep of every place: script9 and
  script10 after TaskBasic.h, script12 after Events.h, garages after garages.h, Vehicle after TimeCycle.h and Camera
  after Automobile.h.
- Stats.cpp's own include moves up to after Automobile.h. Lower down, the headers between Automobile.h and it lose 622
  numbers, and ConstructStatLine (55a780) goes from -2..+2 to 0..+1 of room. With the move, its room is as on main.
- A tail include in Vehicle.h (after the class) was tried first. It's count-neutral but changes no object (492 → 492),
  because the original has the header after headers that come after Vehicle.h too.

By object (cpo2's seq2): carai 11 → 10, carctrl 19 → 17, garages 5 → 3, script9 5 → 4, script10 7 → 6, script12 7 → 6,
Automobile 4 → 1, Vehicle 3 → 1.

**Count windows** (`count-windows.py --shifts -2:2`, every count-fragile function, against main): all the same on
both mains, apart from one. On 5dbcad871, ControllerConfig 52fe10 is `#.###` and train `#####`, both as on main.
- PedGroup 5f8180 `..###`, train 6f8170 `###.#`, AEPoliceScanner 4e6f60 `###..` and EventHandler 4c2610 `#####` are
  unchanged.
- **Init_overlay 5bd830 changes.** Its unit never used VehicleModelInfo.h and now doesn't parse it, so its literals
  are 622 numbers lower (il-dump: "DATA" 116735 → 116113). That puts it at +18, inside the wide window the docs give it
  (0 and +16..+62). `--shifts -4:40` matches at every shift, where main's -2..+2 is `#.###`. So it has more room both
  ways. It isn't cost 0, though. If the maintainer wants exactly 0, the payment is an include of VehicleModelInfo.h
  after Init_overlay.cpp's first Vehicle.h reader. That include has no other backing, so it isn't in this PR.

## The census (main cab4ae61a + this, 479 copies; cen.py's split counts 509 rows, as some copies are in two)

| holder | copies | causes | biggest objects |
|-|-|-|-|
| **unclaimed** | 188 | include/parse order 102, holds across own functions 28, held functions 14, templates 16, implicit members 10, vtable groups 7, single virtuals 4, one header's order 8 | streaming 26, carctrl 11, Events 10, carai 7, AudioEngine 7, AnimBlendNode 6, MemoryMgr 6, Ped 5, PedAttractor 5, TaskCollisionResponse 5 |
| **maintainer: precompiled header** | 127 | merged at another `.pch` offset 104, across own functions 20, inside one header 3 | IplStore 18, AnimManager 12, streaming 11, entryexits 7, carctrl 6, script 5, script10 5 |
| ehs2 (zsrv): EventHandler.obj | 91 | include order 55, vtable groups 34, stub 1, virtual 1 | EventHandler 91 |
| stubs, precompiled or unnamed (stb2's list) | 68 | stubs at header places | streaming 41, script 25, tag 2 |
| hdm (zsrv, #4289): PedIntelligence/TaskCar files | 13 | include order 11 | PedIntelligence 7, Ped 2, TaskCar 2 |
| Camera's count room | 13 | precompiled 7, held 3, holds 2, include 1 | Camera 13 |
| stubs, unnamed | 6 | | phones 2, TimeCycle 2, Frontend 1, StencilShadows 1 |
| twin (identical copies) | 3 | | Collision 3 |

What's in the unclaimed 188:
- **streaming.obj 26 + 10 precompiled + 41 behind its stubs.** Its whole head region follows nullsub_212 and
  EmptyStreamingFunction1 to 3. The first two sit at precompiled headers' places, so this waits on the precompiled
  header.
- **carctrl 11 and carai 7.** Our precompiled Timer.h, Draw.h and General.h copies come first, where the original has
  them after pathfind.h, Placeable.h and Physical.h. player.h's GetLastTargetVehicle leads, ahead of every precompiled
  record. That's the precompiled header's order and its IL, not include lines (inc: every candidate failed).
- **Ped.obj's 5 audio copies.** The original has CAEPedAudioEntity's and CAEPedWeaponAudioEntity's copies after
  PedIK.h's, so Ped.h's three audio includes came after PedIK.h and PedType.h. That move gives Ped 8 → 3 but holds
  **131 own functions** in 16 objects: TaskGoTo 44, PedIntelligence 17, TaskGangs 12, World 11, TaskThreatResponse 7,
  taskallocator 6 and others. It's trial A of aeh's journal, now explained. Since #4288 the audio headers are the unit's
  own IL ahead of Placeable.h (through Physical.h). With them after it, CPlaceable::GetPosition calls the precompiled
  GetTranslate before the unit has enough IL of its own, and every caller waits (docs/symptoms/2026-11-24-0211-*).
  That's a precompiled-header question too.
- Events 10: Events.h's tail readers (TaskGoTo.h, TaskCollisionResponse.h, PedGroup.h, EventHandler.h). It's next to
  ehs2's and hdm's files.
- The rest are 1 to 7 per object: AudioEngine's audio constructors, AnimBlendNode's and QuadTree's held functions,
  MemoryMgr, TaskCollisionResponse's TaskAnims.h destructors and PedGroup's vtable group (PedGroup has no room
  downward), Game's four misnamed `std::allocator<const CTask *>` stubs (stb2), TaskPartner, Bmx and pathfind.

**Not explained by today's rules:** Collision.obj's three twins (they aren't twins by std's exact test) and its
CColBox(), as cpo2 has them. Nothing new.

## For the maintainer

1. **The precompiled header** (127 copies, plus streaming's and script's stub runs, and now Ped.h's audio includes):
   the bounds still don't meet with any list. Each unit's own IL ahead of its first precompiled caller decides the
   holds, so Ped.h's audio includes can only move once the `.pch` leaves the units more IL of their own.
2. **Init_overlay's room:** keep this PR's +18 (more room both ways), or pay it back to exactly 0 with an unbacked
   include.
3. EventHandler's 91 copies and its `.rdata` shift (most of the image's `.rdata` loss) are ehs2's.

## Gates

On this branch rebased onto main 5dbcad871:
- build.py `matches`;
- original sha256 23343eaae1b8ec10;
- patched exe as config/gta_sa_patched.sha256;
- `try-func.py --all` 0 failed;
- `--nonmatching --link-only` built;
- check-relocation 0 bytes with no pointer;
- `link7.py --nonmatching --check` 0;
- gen-ide `--check` 0;
- check-build-tools 0 problems.

`link7.py --compare`: `.rdata` 325 of 332 and `.data` 217 of 217 objects laid out as the original's, the same as main.
`.bss`: bssdump.py on all 473 objects, the same order as main.

Kit: scratchpad/cpo3/, backed up to ~/.cache/gtasa-maintainer/cpo3/:
- `vmi.py`, which finds the include that first brings in Vehicle.h;
- `place.py`, which compiles one unit with an include line at each place in turn;
- `mvinc.py`, `permv.py` (seq2 per-object diffs), `own3.py` (holders as of today) and pch7's bounds kit (`pk/`).
