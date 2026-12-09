# 2026-11-21: hdr, GAME_AIR_RESISTANCE_MASS in handlingMgr.h, paid by VehicleNames' extern at Android's place (#2746)

**Done:**
- `GAME_AIR_RESISTANCE_MASS` is declared once, in handlingMgr.h after `GAME_VELOCITY_CONST`, as Android's
  handlingMgr.h:13 has it. The seven file copies (script11, Automobile, Bike, Planes, boat, handlingMgr, train) go.
  This is dat13's change (its journal of 2026-11-21-0836, "Not done"), blocked on the count.
- Its payment: handlingMgr.h's `extern char VehicleNames[VT_MAX][MAX_KEYWORD_LENGTH];` is ours alone. Android declares
  it in Init_overlay.cpp, after the includes (its :134, `// defined in handlingMgr.cpp`, `extern "C"` there), and that's
  the only unit besides handlingMgr.cpp that reads it. It moves there, with our C++ linkage, as handlingMgr.cpp defines
  it and config/'s rows name `?VehicleNames@@3PAY0O@DA`.

**Learned:** the constant costs 1, not 2: try-func had Stats.cpp's 55a780 failing and PedGroup.cpp's 5f8180 keeping,
which is the windows' answer for +1 (Stats keeps at -10..-5, -3, -2, 0, +2, +3, ...; PedGroup at -4..+1). ControllerConfig's
52fe10 failed too. With the extern out of the header every handlingMgr.h reader is back at 0, and Init_overlay.cpp is
+1 ahead of 5bd830 (room -31..+11). All 19 fragile functions keep in try-func, and the full build matches.

**Found with:** `tools/header-pool.py Vehicles/handlingMgr.h` (its own pull request), the `drop` rows.

**Data:** data-coverage.py on d86537224 against this tree: `.rdata` compiled sections define 0x0 of asm/'s 0xa1a bytes
before and 0xfc after (two more global sections found and the same), so the rows that place them are for the data
pass (dat14).
