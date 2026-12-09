# A count window is mod 64, so when a unit's keys move together, price the moves as one subset sum of measured deltas that wraps them back in from below

Family: tools

**Symptom:** several header moves (inline bodies or declarations going home) each cost a count-fragile unit a few
symbols ahead of all its keys. The unit has no room above 0, so each move priced alone breaks it, and they all stay
tagged. On main d7b56e3c7 Camera.cpp's room was -12..+0. gHCM was at 19, the top of Process_DW_HeliChaseCam's
(51a740) window 7..19. So xpr (#4086) tagged 49 copies `FAKEMATCH (#4061)`, and c51 could only send home
`IsThrowWeapon` (+2) by paying it back between the keys
([11-24-1405](2026-11-24-1405-two-fragile-functions-whose-keys-move-together-can-want-disjoint-windows-so-write-each-window-as-a-range-of-one-keys-number-and-solve-for-the-payment.md)).

**Try:** price the moves together. A window is a range of a key's number mod 64, so a room of -12..+0 is also
+52..+64: a set of moves worth 52 to 64 wraps the keys round and brings them back into the window from below. cmk
(#4095) measured each #4061 move alone with il-dump on the base. For each move it recorded the delta of every key that
matters: Camera.cpp's own gHandShaker, gHCM and persistantLampPostPosBirdy, plus TheText, the "BUSTED" literal and
TheCamera, and the keys of EventHandler 4c2610, PedGroup 5f8180, Stats 55a780 and ControllerConfig 52fe10. It then
searched for a subset that puts every key in its window at once. The table and the windows are in cmk's comment on
#4061, and its kit is `~/.cache/gtasa-pc/fm/cmk/` (`items.py` has the moves as text edits, `meas.py` the il-dump deltas and
`model.py` the subset search). The landed set:

| moves | each key ahead of Camera.cpp's |
|---|---|
| Camera.h's four frustum getters, in-class (Entity.cpp's copies) | +8 |
| PedIntelligence.h's four getters (EventHandler +5) | +8 |
| hud.h's textBoxWidth, BigMessageInUse, SetHelpMessageWithNumber | +7 |
| Pad.h's two mouse-wheel getters | +4 |
| Vehicle.h's IsVehiclePointerValid, DestroyVehicleAndDriverAndPassengers | +4 |
| Entity.h's two, AnimManagerData.h's two, handy.h's one | +3 each |
| replay.h's IsPlayingBack, Collision.h's two | +2 each |
| ten one-symbol homes (Heli.h, TaskAttack.h, Pad.h's LittleTest, specialfx.h, ...) | +1 each |

Together they are +54 on all three of Camera.cpp's keys. gHCM goes 19 to 9, and gHandShaker and
persistantLampPostPosBirdy both go 43 to 33. 33 tags went with the same bytes, and Camera's room went from -12..+0 to
-2..+10 (Camera.cpp:465-466). Every other fragile unit the set reaches has to be in the sum too. The same set gives
EventHandler +27, the top of its 0..27 window (it also keeps at 37..63), so the moves that would have pushed it into
28..36 stayed out:

- Camera.h's externs of gbFirstPersonRunThisFrame, gCurCamColVars and gCurDistForCam (EventHandler +3, Camera 0);
- Init_overlay.cpp's five homes (+1 each).

PedGroup (+30) and Stats (+34 and +12) were paid with include moves
([11-24-1647 (include)](2026-11-24-1647-a-key-behind-a-first-include-that-pulls-in-every-header-moves-only-when-another-header-leaves-the-stretch-ahead-of-it.md)).
Measure each move's delta, because cwpredict misprices some of them
([11-24-1647 (split)](2026-11-24-1647-a-home-for-a-global-the-unit-defines-between-two-of-its-keys-moves-only-the-keys-ahead-of-the-definition-and-cwpredict-misprices-it.md)).

The next round's lead is in the same table. ConvertPedNode2BoneTag's home is a "split" +2 that moves gHandShaker alone.
With a backed +2 between gHandShaker and persistantLampPostPosBirdy, it fits, and so do the three Camera.h externs
and Init_overlay's five: EventHandler lands on exactly 37, gHCM on 16, and gHandShaker and persistant both on 40. Only
+1 of that payment is honest so far: M16_1stPerson's `bZoomIn`, a no-location local in the DWARF.

cmk2 (#4098) landed that round with both halves paid: `bZoomIn` and ProcessDWBustedCam1's `bustedDWFOV2`, another
DWARF local the file lacked
([11-24-1647 (split)](2026-11-24-1647-a-home-for-a-global-the-unit-defines-between-two-of-its-keys-moves-only-the-keys-ahead-of-the-definition-and-cwpredict-misprices-it.md)).
It also found the other units' maps have gaps. ControllerConfig, Stats and carctrl kept at +6, +14 and +10, outside
their rooms, so the sum has to be tested against every shift of each map
([11-24-2045 (gaps)](2026-11-24-2045-a-fragile-functions-keep-map-has-gaps-so-test-a-combined-move-against-all-64-shifts-not-only-the-room-round-0.md)).
