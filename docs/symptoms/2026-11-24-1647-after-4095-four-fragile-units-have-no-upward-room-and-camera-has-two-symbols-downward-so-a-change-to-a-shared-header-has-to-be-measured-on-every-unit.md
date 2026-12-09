# After #4095 four fragile units have no upward room and Camera has two symbols downward, so a change to a shared header has to be measured on every unit

Family: tools

**Symptom:** you add something to a header many units read (an inline body, a declaration, an enumerator, an
include), or take something out of one. The build then stops matching in a unit you never opened, because a
count-fragile function there sits at the edge of its window.

**Try:** before landing, check the change against each fragile unit's room on the main you merge with. Both of these
measure all 64 shifts and keep the windows mod 64:

- `tools/count-windows.py --shifts -32:31`. `--reads Core/Pad.h` lists the fragile units whose includes reach a
  header, without compiling.
- crX's `cwprobe.py --repo WT --full` (`~/.cache/gtasa-pc/research/crX/bin/`).

Then price the change per unit with il-dump. A change of k symbols ahead of a unit's keys fits only if k is inside
its room, or lands on a keep outside it
([11-24-2045 (gaps)](2026-11-24-2045-a-fragile-functions-keep-map-has-gaps-so-test-a-combined-move-against-all-64-shifts-not-only-the-room-round-0.md)).
aud50 measured these rooms on #4095's tree (8398fd772; 1344 compiles), and they equal cmk's. aud51 measured them again
on #4098's (62feace51), and they equal cmk2's. Only RW edits moved the RW rooms after that: dcl3 (#4099) and aud52
(#4102) moved d3d9convrt, rwm (#4103) the other three
([11-24-2113 (VC6)](2026-11-24-2113-vc6-count-windows-wrap-mod-64-too-so-measure-a-renderware-home-by-a-pad-sweep-at-the-home-header-with-the-move-applied.md)),
and rwh (#4105) all but batextur
([11-24-2252 (platform header)](2026-11-24-2252-a-renderware-struct-whose-dwarf-body-is-in-libgtasas-platform-header-goes-to-pcs-d3d9-twin-included-right-after-its-typedef-and-a-decl-file-in-a-cpp-sends-a-type-back-into-its-c.md)).
ordz (#4101), rwh and ordy (#4106) left the game's rooms as they were, by their own cwprobe `--full` and by aud54's
and aud55's on #4105 and #4106. ordf's #4108, merged after them, moved carctrl to -16..+27 and AEPedSpeech to
-8..+32, so carctrl has upward room again. ordw's #4110 then moved carctrl to -16..+25, AEPoliceScanner to -3..+3,
StencilShadows to -31..+1 and SurfaceTable to -31..+8 (crX cwprobe `--full` on its head 244fb9616, with #4108 in).
ordc measured the same rooms with #4111 in too, on #4112's head d15584bb6:

| unit (function) | room after #4095 | room after #4098 (RW: after #4103) | after #4110 (RW: after #4105) |
|---|---|---|---|
| EventHandler 4c2610 | -31..+0 | -0..+32 (keeps to +54) | -0..+32 (keeps to +54) |
| train 6f8170 | -31..+0 | -8..+32 | -8..+32 |
| PedGroup 5f8180 | -5..+0 | -2..+3 | -2..+3 |
| ControllerConfig 52fe10 | -12..+0 | -1..+0 (then +5..+7) | -1..+0 (then +5..+7) |
| Stats 55a780 | -0..+1 | -0..+3 (scattered keeps above) | -0..+3 |
| carctrl 430050 | -0..+5 | -2..+0 (then +14..+61) | -16..+25 (then +28..+44) |
| AEPoliceScanner 4e6f60 | -1..+5 (own stream -8..+5) | -1..+5 | -3..+3 (then +23..+40) |
| Camera | -2..+10 | -9..+3 | -9..+3 |
| Camera's 518500, 51a740, 51b120, 51b850 | -5..+32, -2..+10, -12..+30, -7..+29 | -15..+30, -9..+3, -19..+23, -14..+22 | -15..+30, -9..+3, -19..+23, -14..+22 |
| StencilShadows 710d50 | -31..+3 | -31..+3 | -31..+1 |
| TaskAttack 6240b0 | -31..+5 | -31..+0 (+1, +2 differ) | -31..+0 (+1, +2 differ) |
| AEPedSpeech 4e4840 | -15..+32 | -20..+32 | -8..+32 |
| gangwars 443de0 | -31..+20 | -31..+10 | -31..+10 |
| shopping 49b6a0 | -10..+32 | -24..+32 | -24..+32 |
| Init_overlay 5bd830 | -27..+21 | -31..+12 | -31..+12 |
| SurfaceTable 55d0e0 | -31..+14 | -31..+10 | -31..+8 |
| TaskPolice 68dc60 | -31..+21 | -31..+15 | -31..+15 |
| RW (VC6) d3d9convrt 8001e0 | -31..+23 | -31..+22 (-31..+17 after #4099; -31..+20 after #4105) | -31..+20 |
| RW (VC6) batextur 7f3ea0, bamatrix 7f16c0, baclump 749f70 | -22..+8, -31..+2, -22..+1 | -9..+3, -16..+20, -10..+13 (after #4105: -9..+3, -18..+17, -9..+14) | -9..+3, -18..+17, -9..+14 |

After #4110, the edges are the same as after #4098 except carctrl's: ControllerConfig and TaskAttack have no upward
room, and Stats and EventHandler none downward. Next come PedGroup with 2 downward, AEPoliceScanner with 3 each way
and Camera with 3 upward. ordr's #4113 (TaskGangs.cpp, batextur.c and TaskPolice.cpp) and aud57's #4115 (Camera.cpp)
left every room in the last column as it was, batextur's -9..+3 included, by their own crX cwprobe `--full` (on
805b4be0c, and on 53b90442b with #4113 in): every fragile function still at 0.

After #4098, the one-sided edges are different. carctrl, ControllerConfig and TaskAttack have no upward room, and
Stats and EventHandler none downward. Camera has 3 upward with gHCM at 16 of 51a740's 7..19, and every other unit has
at least 1 each way. The RW functions move only with RW edits.

On #4095's tree, one new symbol ahead of the keys broke EventHandler, train, PedGroup or ControllerConfig, in any header
they read. Removing one broke Stats or carctrl, and removing three broke Camera. #4061's remaining tags were blocked by
exactly these edges: EventHandler at the top of its 0..27 window, and 51b850's persistantLampPostPosBirdy >= gHandShaker
([11-24-1647
(split)](2026-11-24-1647-a-home-for-a-global-the-unit-defines-between-two-of-its-keys-moves-only-the-keys-ahead-of-the-definition-and-cwpredict-misprices-it.md)).
A change that breaks one of these can still land if a set of measured moves sums round the window ([11-24-1647 (mod
64)](2026-11-24-1647-a-count-window-is-mod-64-so-when-a-units-keys-move-together-price-the-moves-as-one-subset-sum-of-measured-deltas-that-wraps-them-back-in-from-below.md)).
The rooms move with every header change on main, so re-measure on your own base. For a precompiled-header edit, also run
the three units with a PCH key with `--own` (Camera's 51b850, StencilShadows, AEPoliceScanner's 4e6f60). Raw numbers:
`~/.cache/gtasa-pc/fm/aud50/cwprobe-full.txt` (#4095) and `~/.cache/gtasa-pc/fm/aud51/cwprobe-main.txt` (#4098). #4098
landed by using the gaps, so after it the binding edges are the ones in the right-hand column. The count-blocked #4061
tags it left are blocked by 51b850's order between gHandShaker and persistantLampPostPosBirdy (the six tags on copies of
Camera.h's four externs, and Globals.h in Camera.cpp) and by EventHandler and PedGroup (CustomCarEnvMapPipeline.h's PCH
move is -6, and EventHandler has no downward room; rwm, #4103).

**After #4131 and #4144 (wid, 2026-11-25).** The merges since #4113, hdr's #4131 among them, moved most rooms. wid
measured them on main 2f180b294 (crX cwprobe `--full`, shifts 0..63), then widened Stats, ControllerConfig and three
wide units with the same bytes
([11-25-1706 (left out)](2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md),
[11-25-1706 (2-D)](2026-11-25-1706-a-unit-whose-keys-sit-in-two-groups-has-a-two-dimensional-count-map-so-sweep-a-shift-of-the-later-group-alone-before-calling-it-out-of-room.md)).
aud61 measured main 690b6c7ab (#4143 and #4144 merged) and got the right-hand column exactly:

| unit | main 2f180b294 | after #4144 (690b6c7ab) |
|---|---|---|
| AEPedSpeech 4e4840 | -1..+32 | -1..+32 |
| AEPoliceScanner | -3..+11 | -3..+11 |
| carai 41da30 (order-fragile) | -31..+32 | -31..+32 |
| carctrl 430050 | -20..+5 | -20..+5 |
| gangwars 443de0 | -27..+32 | -27..+32 |
| shopping 49b6a0 | -24..+32 | **-11..+32** |
| Camera (joint) | -1..+11 | -1..+11 |
| ControllerConfig 52fe10 | -10..+1 | **-4..+7** |
| Init_overlay 5bd830 | -23..+25 | **-4..+32** |
| Stats 55a780 | -1..+0 | **-5..+3** |
| SurfaceTable 55d0e0 | -31..+16 | **-31..+29** |
| EventHandler 4c2610 | -31..+8 | -31..+8 |
| PedGroup 5f8180 | -2..+3 | -2..+3 |
| StencilShadows 710d50 | -28..+9 | -28..+9 |
| TaskAttack 6240b0 | -31..+7 | -31..+7 |
| TaskPolice 68dc60 | -6..+32 | -6..+32 |
| train 6f8170 | -6..+32 | -6..+32 |
| RW (VC6) d3d9convrt, batextur, bamatrix, baclump | -31..+20, -9..+3, -18..+17, -9..+14 | the same |

After #4144 the tightest edges are Camera's -1 (gHCM at 8 against 51a740's floor of 7) and AEPedSpeech's -1 downward,
then PedGroup's -2..+3 and AEPoliceScanner's -3..+11. No unit is at 0 on either side. A +2 backed addition to the
precompiled header would fit every unit (wid: Stats -7..+1, PedGroup -4..+1, ControllerConfig -6..+5, Camera -3..+9),
and +3 breaks PedGroup. Raw numbers: `~/.cache/gtasa-pc/fm/wid/roomtable.md` and
`~/.cache/gtasa-pc/fm/aud61/cwprobe.log`.

**After #4149 (cs2, 2026-11-25).** cs2's payment for #4061's last fix is +2 net in the precompiled header, and the fix
itself is -2 in every unit that reads Shadows.h. Camera.cpp reads it ahead of its keys, so they stayed (gHCM still 8).
Init_overlay.cpp includes it too, and its room didn't move. The other fragile units' keys moved +2 ([11-25-1845 (PCH
payment)](2026-11-25-1845-a-backed-precompiled-header-payment-is-a-home-move-into-it-of-something-pc-has-paid-down-with-declarations-nothing-defines.md)).
cs2 measured the rooms with crX cwprobe `--full` on its change over 690b6c7ab, and aud63 got the same table on #4149's
merged tree (9425b6468, whose tree is main's 9ba3b8743; 1344 compiles). #4150 and #4151 change comments and docs only.

| unit | after #4144 (690b6c7ab) | after #4149 (9ba3b8743) |
|---|---|---|
| AEPedSpeech 4e4840 | -1..+32 | **-3..+32** |
| AEPoliceScanner | -3..+11 | **-5..+9** |
| carai 41da30 (order-fragile) | -31..+32 | -31..+32 |
| carctrl 430050 | -20..+5 | **-22..+3** (breaks at +4 and +5, keeps again from +6 to +38) |
| gangwars 443de0 | -27..+32 | **-29..+32** |
| shopping 49b6a0 | -11..+32 | **-13..+32** |
| Camera (joint) | -1..+11 | -1..+11 (518500 -7..+12, 51a740 -1..+11, 51b120 -11..+31, 51b850 -6..+30) |
| ControllerConfig 52fe10 | -4..+7 | **-6..+5** |
| Init_overlay 5bd830 | -4..+32 | -4..+32 |
| Stats 55a780 | -5..+3 | **-7..+1** (a gappy map) |
| SurfaceTable 55d0e0 | -31..+29 | **-31..+27** |
| EventHandler 4c2610 | -31..+8 | **-31..+6** |
| PedGroup 5f8180 | -2..+3 | **-4..+1** (keeps at 60..63, 0 and 1) |
| StencilShadows 710d50 | -28..+9 | **-30..+7** |
| TaskAttack 6240b0 | -31..+7 | **-31..+5** |
| TaskPolice 68dc60 | -6..+32 | **-8..+32** |
| train 6f8170 | -6..+32 | **-8..+32** |
| RW (VC6) d3d9convrt, batextur, bamatrix, baclump | -31..+20, -9..+3, -18..+17, -9..+14 | the same |

After #4149 the tightest edges are upward: PedGroup's +1 (any +2 PedGroup.cpp reads ahead of its keys, so any
precompiled-header addition, breaks it), Stats' +1 and carctrl's +3. Downward, Camera still has 1 (gHCM at 8 against
51a740's floor of 7), so a -2 on Camera's keys, as the bare CShadows fix was, breaks it. Raw numbers:
`~/.cache/gtasa-pc/fm/aud63/g1-cwprobe.log` (merged tree) and `g2-cwprobe.log` (#4151's head).
