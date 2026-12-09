# A header body moved to its `.cpp` takes its symbols from every reader, so each move frees count room and shifts it between units

Family: tools

**Symptom:** a count-fragile function needs upward room for a backed change, such as a declaration a payment removed
that should come back
([11-27-1648](2026-11-27-1648-upward-count-room-is-the-scarce-direction-so-price-a-precompiled-header-change-against-the-0-1-3-shifts-and-the-payment-menu.md)),
and there's none. Camera.cpp's 51a740 was at -12..+0 on c72915f1a, and Stats.cpp's 55a780 at -8..+0. Nearly every
backed #3750 change adds symbols.

**Try:** move a header body that libGTASA's DWARF defines in the `.cpp` to that `.cpp`, the lever of
[11-27-2129](2026-11-27-2129-a-header-body-that-libgtasas-dwarf-and-android-define-in-the-cpp-goes-there-and-takes-its-symbols-out-of-every-other-reader.md),
and price it as a payment. The declaration stays in the class. Every unit that reads the header but not the `.cpp`
loses the body's symbols, so the shift goes down and frees room upward. hdm priced every candidate on main c72915f1a
(#3750 [7228818924](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7228818924)). Its method:

- `fm/hdm/kit/scan.py` lists what libGTASA's DWARF (inline instances included) defines in a `.cpp` and PC defines in
  a header;
- `nm -D` gives each one's binding (all are `T`, so each move is a plain definition,
  [the binding file](2026-11-28-0151-libgtasas-symbol-binding-decides-a-cpp-definitions-inline-spelling-a-strong-t-symbol-is-a-plain-definition-and-a-weak-w-one-an-inline.md));
- each move was applied alone, try-func'd, and run through `cwprobe --full --only <its fragile readers>`;
- `fm/hdm/kit/cwshift.py` reads off the exact change d: the shift for which the new map is the old one moved by d,
  mod 64.

| body (PC header) | libGTASA's `.cpp` (DWARF) | d in its fragile readers | verdict |
|-|-|-|-|
| CTaskSimpleCarDrive::StopBopping (TaskCar.h) | TaskCar.cpp:6908 | **-2**: Camera -12..+0 → -10..+2, EventHandler, train; 0 in carctrl, gangwars, PedGroup, TaskAttack, TaskPolice | landed (#4290), TaskCar.cpp:3366 |
| CPedStuckChecker() (PedIntelligence.h) | PedIntelligence.cpp:71 | **-2**: Camera, Init_overlay, EventHandler, PedGroup (-4..+1 → -2..+3), TaskPolice, train, gangwars, carctrl | priced in #4289; **kept in the header** after #4288 (PedGroup, [the pair file](2026-11-28-0151-two-prs-that-each-pass-can-break-a-count-window-together-so-predict-the-pair-from-one-prs-shift-and-the-others-map.md)) |
| CJoySticks::ClearJoyInfo (win.h) | osw.cpp:315 | **-2**: ControllerConfig -6..+6 → -4..+8, its only fragile reader | landed (#4290), osw.cpp:180 |
| CFont::GetHeight (font.h) | font.cpp:1929 | -1, but **Stats 55a780 differs**: its map changes shape, not just shifts | blocked; and nothing calls it, so a plain definition would add code the original lacks |
| CVehicle::ReduceVehicleDamage (Vehicle.h) | Vehicle.cpp:2034 | **-6**: Camera → -6..+6, Stats → -2..+6, but **PedGroup 5f8180 differs** (it had -4) | blocked; uncalled too |
| CPedAttractor's operator new/delete (PedAttractor.h) | PedAttractor.cpp:523/530 | PedGroup 5f8180 differs (hld2) | known blocked |
| GetEscapeJustDown, SetWeaponLockOnTarget, CCredits::Render, CPools::Save/Load | Pad.cpp, Ped.cpp, credits_overlay.cpp, savegame_overlay.cpp | none measured | not movable: PC's users or copies are in other units (Frontend 572db0, script4 481050, Main 53d5b0, GenericGameStorage_overlap 5d0880/5d0890) |

All file and line cites in the second column are libGTASA's. Each moved body was a `-2`: a member function's body
gives up two symbols in a reader that doesn't define it.

**Room shifts between units, it isn't only freed.** A move takes the same d from every reader, so a unit with room
to spare can end up at an edge. hdm's three moves together, on main 9f638205e, all 26 fragile functions at shift 0:

| unit | before | after |
|-|-|-|
| Camera | -12..+0 | **-8..+4** (+4 of upward room) |
| EventHandler | -8..+32 | -4..+32 |
| ControllerConfig | -6..+6 | -4..+8 |
| PedGroup | -4..+1 | -2..+3 |
| Init_overlay | -4..+32 | -2..+32 |
| train | -2..+32 | **-31..+0** |
| Stats | -8..+0 | -8..+0 |

train's "-31..+0" overstates its loss. Its map has one gap, at -3 before and at +1 after, and every other shift up to
+31 passes, so after the trade only a net +1 there fails (aud119, #3750 7229829803). aud119 called the trade good on
its own: Camera goes from one passing bucket to five, and train gives up exactly one.

**What it doesn't pay for.** Restoring #4232's 11 declarations needs about +22 in Camera, and #4274's 19 CPad
declarations about +19. The +4 (+6 on #4290) covers neither, and Stats gains nothing, so sum9's q6 still decides those
payments (#3296 [7228850502](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7228850502)). Today
the rooms are Camera -6..+6, Stats -4..+4, PedGroup -1..+4, ControllerConfig -0..+12, EventHandler
-5..+32, train -1..+32, Init_overlay -18..+32 and TaskPolice -31..+5 (aud120 on adc777a40, with #4293 and #4294; inl2 measured #4295 leaving cwprobe's JSON as it was).
