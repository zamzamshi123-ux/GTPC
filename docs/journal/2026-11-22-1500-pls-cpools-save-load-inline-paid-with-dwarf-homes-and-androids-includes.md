# 2026-11-22: #3751 (pls, pls2) CPools::Save/Load inline in Pools.h, paid with DWARF class homes, Android's includes and fluff.h's CScrollBar

**Done:** CPools::Save and Load (5d0880, 5d0890) are in-class bodies in Pools.h, as inl3 wrote them. Their rows moved
from savegame_overlay.csv to GenericGameStorage_overlap.csv, whose run they head in the original. That file is their one
caller. They keep PC's bytes.

On main b178dcb54, the move costs 4 ahead of PedGroup.cpp's key (CTaskComplexSequence's constructor, 47685 to 47689).
It flips three functions: 5f8180, Init_overlay.cpp's 5bd830 and Camera.cpp's 51a740. Camera is new since pcb's map:
#3806 left Camera at its window's edge. `count-windows.py --shifts -32:31` with the move in gave 5f8180 -9..-4, 5bd830
-32..-4, -2 and +13..+31, and 51a740 -20..-18, -13..-1 and +21..+28.

It's paid by five real changes, none of them a pad:
- **CPedSaveStructure in Ped.h**, after CPed, where libGTASA's DWARF declares it (Ped.h:549) and Android's Ped.h has
  it (:574). It was in SaveStructures.h, which only savegame_overlay.cpp reads. +25 in every Ped.h reader;
- **script.h includes Debug.h**, as Android's script.h does (:3), and the DWARF's (script.h:4). +98 for
  AEPedSpeechAudioEntity, Camera, EventHandler and PedGroup, the units that didn't read Debug.h yet;
- **CGangWarsSaveStructure in gangwars.h** (pls2), where libGTASA's DWARF declares it (gangwars.h:79). +27 for
  carctrl, Init_overlay, Stats and streaming;
- **Events.h includes IKChain.h**, as Android's Events.h:25 does. +331/332 for carai, carctrl and train;
- **CScrollBar in fluff.h** (pls2), Android's fluff.h:25-49, from libGTASA's DWARF. Only Init_overlay of the fragile
  units reads fluff.h.

Totals: PedGroup +123 (59 mod 64, so the key lands at 4 in its 0-5), Camera +123. Every other fragile unit lands
inside its window (checked with try-func, not the map).

**Main moved three times** while this was measured, and each move changed which payment fits:
- On b178dcb54, Ped.h + Debug.h fit the map but flipped Stats' 55a780. CGangWarsSaveStructure in gangwars.h (the
  DWARF's gangwars.h:79, +27) fixed Stats but flipped carctrl's 430050, and Events.h's IKChain.h (Android's :25) fixed
  that. All gates passed on that tree, with 127 COMDATs from another object down to 19.
- #3812 (pay13) changed Frontend.h, and then ControllerConfig.cpp's 52fe10 failed at +25. The `SETTINGS_VERSION_NUM`
  constant (+1) put it back.
- #3822 (blk2) changed cheat.h, Vector2D.h, Stats.cpp and Init_overlay.cpp, and then 55a780 and 5bd830 failed. A
  try-func table of Stats over the 32 subsets of the five save-structure and clothes.h changes showed it matches with
  gangwars.h's move taken out. So did Init_overlay and carctrl, and with it gone, IKChain.h wasn't needed either.
- #3825 (nol8) added a constant DWARF local to ControllerConfig.cpp's AffectControllerStateOn_ButtonDown, ahead of
  52fe10, and 52fe10 differed by 3 bytes (pls2). That local is +1 in the same unit, so it does what the constant did,
  and the constant is taken out again: SETTINGS_VERSION_NUM is left for a later payment (Android's
  controllerconfig.h:13, +1 for Camera, ControllerConfig and Init_overlay).
- #3832 (cam3) took declarations out of Frontend.h, autopilot.h and Vector2D.h and added some to Camera.h, Placeable.h
  and handy.h, and then Stats' 55a780 differed by 3 bytes (pls2). Its map on that tree matched at +1..+3, +5..+8, -2,
  -3 and -8. CGangWarsSaveStructure in gangwars.h, CVehicleSaveStructure in Vehicle.h and CPlayerInfoSaveStructure in
  player.h each fixed Stats under try-func. The last two broke Camera's 51b120 and 51b850, 5bd830 and 5f8180.
  gangwars.h broke carctrl's 430050 (and the two callers it inlines into) and Init_overlay's 5bd830. Events.h's
  IKChain.h fixed carctrl again, as on b178dcb54. 5bd830's map then matched at -16..-8, -6 and +8..+16, and
  CScrollBar, from a diff of Init_overlay-only headers' names against the DWARF headers, fixed it.
  Tried and not used: Android's loadingscreen.h include in Stats.cpp (its :37: costs 0, loadingscreen.h is in the
  precompiled header), Android's order for menusystem.h's FindCarColourFromGrid/IsCarColourInGrid (Stats still
  differs), and CTagManager::RenderCB/CreateTagPipeline in tag.h (Android's tag.h:51, :53: they fixed Stats and Init
  under try-func but broke 49b6a0, 51a740, 52fe10 and 5f8180 in the build, because tag.h is in the precompiled
  header).

**Windows** (`count-windows.py --shifts -32:31` on the branch merged with main 88df2d0fe, before #3832 and the
gangwars.h/IKChain.h/CScrollBar items, pls2): every fragile function matched at 0. 5f8180 -4..+1, 5bd830 -29..+19, 51a740 -11..+1, 55a780 -0..+2, 430050 -32..+5, 49b6a0
-32..+1, 4e6f60 -0..+12, 52fe10 at 0 only; the rest have 11 or more either side. On the final tree all match at 0 (build.py,
try-func --all); the windows weren't re-mapped.

**How it was found:**
1. pcb's best combination plus Sprite.h was a dead end. After #3792, Sprite.h's only `add` rows are CSprite's
   constructor and destructor (+2) and a 15-argument RenderOneXLUSprite. That overload is mobile's: ours notes that
   CClouds::Render pushes two arguments fewer.
2. header-pool's rows were re-checked against today's windows, and still had no backed removal ahead of PedGroup's
   key. Neither did a scan of the in-class bodies ours has and Android's headers lack: each one has a PC copy noted
   for it.
3. **A class-home and include diff** against Android's headers and the DWARF found what header-pool can't see
   ([symptom](../symptoms/2026-11-22-1500-androids-header-includes-and-dwarf-homes-are-a-backed-pool-and-header-payments-need-try-func-not-the-shift-map.md)).
   Ahead of PedGroup's key, Android's PedGroup.cpp reads 17 game headers that ours doesn't, so it isn't "Android's set
   plus one". Among them are clothes.h, Pad.h, TaskAnims.h, TaskCar.h and TaskGoTo.h, mostly through Events.h's
   includes. Android's RW and OS headers aren't counted here. I measured 18 candidates with il-dump on every fragile
   unit, ran a subset search on the windows, and checked the answers with try-func.

**Left:** CObjectSaveStructure, CVehicleSaveStructure, CPlayerInfoSaveStructure, CPlayerPedDataSaveStructure and
CGangWarsSaveStructure are still in SaveStructures.h, which isn't a libGTASA header. Each is backed for its DWARF home:
23, 27, 29 and 27 symbols for all but CPlayerPedDataSaveStructure. That one also needs clothes.h in player.h
(Android's player.h:4) and Wanted.h for its inline bodies. Android's Events.h has 14 more includes than ours. They're
the pool for the next count payment, and their costs are in the symptom.

**Re-fit after a merge (pls2):** when the branch's build doesn't match, `try-func.py` and `count-windows.py` compare
against that failed build, so a map made then says every function "matches" at 0. Build origin/main first in the same
worktree (it matches), check the branch out again and run them without building: they compare against the original's
bytes. That map gave 52fe10 `#` at -1 and +1 and `.` at 0 on the merged tree, and with the constant out, try-func of
ControllerConfig.cpp, Camera.cpp and Init_overlay.cpp (the only fragile readers of controllerconfig.h) was 0 failed.

**`count-windows.py --reads` doesn't see the precompiled header** (pls2): src/Game/precompiled.h's headers (tag.h,
stuntjump.h, loadingscreen.h, shopping.h, entryexits.h, specialfx.h, PC_PlantsMgr.h and the rest) come ahead of
every game unit, so an edit to one reaches every fragile unit, whatever `--reads` lists. Check precompiled.h before
picking a header for a narrow payment.
