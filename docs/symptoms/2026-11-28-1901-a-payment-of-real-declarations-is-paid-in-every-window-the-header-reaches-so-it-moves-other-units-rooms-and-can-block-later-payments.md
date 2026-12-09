# A payment of real declarations is paid in every window the header reaches, so it moves other units' rooms and can block later payments

Family: tools

**Symptom:** a count payment balances the one unit it was made for, and the next payment in another unit, priced on an
older main, no longer fits. pgw's #4335 (#3750 [7242050103](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242050103))
landed two moves the original's copy runs back, each paid with declarations libGTASA's DWARF has and an earlier PR had
removed:

- **CPedStuckChecker's constructor** goes out of PedIntelligence.h into PedIntelligence.cpp (now :133; libGTASA's
  :71, before TestPedStuck; the original's copy 5ff980). That takes 2 symbols from every reader whose key follows the
  class, and PedGroup's 5f8180 then differs. It's paid in the same header by CPedIntelligence's
  ActivateEffectScanner and DeActivateEffectScanner (src/Game/Peds/PedIntelligence.h:996-997; the DWARF's :1434-1435),
  which #4202 had removed. Every map is main's again but TaskPolice's 68dc60, whose key lies between the two edits (-2).
- **PedGroup.cpp's TaskAnims.h** right after PedGroup.h (now :23) costs -7 at 5f8180. It's paid by `ms_iQueueSize` and
  CountEvents in both inform queues (src/Game/Event/Events.h:109 and :118, :142 and :151; the DWARF's :158/:153 and
  :211/:206), which #4251 had removed: +6, so a net -1 inside PedGroup's -1..+4. CountTasks, the queues' third
  declaration, doesn't compile in carai, carctrl, gangwars or PedGroup, where its SArray isn't declared, so it stayed
  out. Events.h's +2 alone, for the constructor, was tried first: gangwars reads Events.h but not the class, and differed.

PedGroup.cpp is read by nothing else, but Events.h is read by carai, carctrl, Init_overlay, EventHandler, PedGroup,
train, gangwars, TaskPolice and TaskAttack. So the +6 is paid in every one of their windows. crX cwprobe `--full` on
main e6ddd3028 (cen9, `fm/cen9-rooms.txt`; aud134 got the same):

| room | before #4335 | after |
|-|-|-|
| PedGroup 5f8180 | -1..+4 | -0..+5 |
| Init_overlay 5bd830 | -31..+7 | **-31..+1** |
| carctrl 430050 | -31..+11 | -31..+5 |
| train 6f8170 | -31..+17 | -31..+11 |
| EventHandler 4c2610 | -24..+30 | -30..+24 |
| gangwars 443de0 | -31..+0 | -3..+32 |
| TaskPolice 68dc60 | -20..+32 | -24..+32 |

Most are the old map turned by six shifts (PedGroup's by one, its net -1), and gangwars, which had no upward room,
now has it. Camera, Stats, ControllerConfig, AEPoliceScanner, TaskAttack and AEPedSpeech kept theirs (Camera and Stats
don't read Events.h).

**Try:** price a payment in every reader of the header it goes in, not only in the unit it pays for, and write the
rooms after it in the PR, as pgw did. Then check the next payment against the narrowest of them:

- **What #4335 blocked.** aud134's audit (#3750 [7242983673](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242983673))
  found the declarations real (armv7 and arm64 agree, neither .so has a symbol for them, and the text is word for
  word what #4202 and #4251 removed) and the move sound. But with Init_overlay at -31..+1, any net +2 in a header it
  reads ahead of its key (PedIntelligence.h, PostEffects.h, Pad.h, FileLoader.h, cheat.h, pathfind.h, Events.h) was
  out: pathfind.h's CPathNode bodies (+6 in every pathfind.h reader, pgw), pgw's FileLoader.h combination, the
  restorations of what #4232 (PostEffects.h) and #4274 (Pad.h) removed, and Init_overlay's own SetWeaponInfo if it cost
  more than +1.
- **Rooms move back too.** The maintainer's #4337 then moved Init_overlay.cpp's WeaponModelInfo.h to the original's
  place (src/Game/Core/Init_overlay.cpp:2203-2205), and cpo4 measured LoadHandlingData's window at -25..+31 with
  `count-windows.py --only Init_overlay --shifts -32:31` (one shift of 64 fails;
  [cpo4's journal](../journal/2026-11-28-1800-cpo4-census-by-image-bytes-three-work-packages-and-init-overlays-weaponmodelinfo-h.md)).
  So the +1 limit is gone by that measure. It wasn't re-probed with cwprobe `--full` for this file. Re-measure every
  room on the main you're on before pricing a payment, and don't carry a block over from an older one.
- **q6 is the same pool both ways.** Removing a DWARF declaration PC lacks widens a room, and putting one back pays
  for a move ([11-25-1706](2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md),
  [11-26-1812](2026-11-26-1812-a-count-payment-adds-only-what-pc-has-and-may-remove-a-dwarf-declared-member-pc-lacks-though-the-original-probably-had-it-as-an-unused-inline.md)).
  #4335 put back 8 of the 18 that #4202 and #4251 removed. That fits either answer to q6 (sum6's: should a removal
  skip a member whose DWARF lines show a body? and B1: may DWARF-declared members PC lacks be removed as payments?),
  which is still the maintainer's. What's left in the pool is in zsrv's scratch `fm/pgw-result.txt`: CPedIntelligence's
  other six DWARF declarations (:1365-1466), CAttractorScanner's DeActivate and IsActivated (:207-208), CVehicleThreats'
  ClearThreats (:708), CountTasks where SArray is declared, and FileLoader.h's LoadMapZones, LoadMultiBuilding,
  ReloadObject, LoadMLOInstance and LoadBBFromCollisionFile.
