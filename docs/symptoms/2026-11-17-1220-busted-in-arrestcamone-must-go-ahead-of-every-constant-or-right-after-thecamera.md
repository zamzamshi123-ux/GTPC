# "BUSTED" in ArrestCamOne must be let go ahead of every constant or right after TheCamera, so Camera.cpp has no room up

Family: locals

**Symptom:** a declaration of two symbols in a header Camera.cpp reads (CPad's `nullsub_330` and `sub_541A60` as
members, 53fb40 and 541a60) flips `CCam::ProcessArrestCamOne` (518500) and `Process_DW_HeliChaseCam` (51a740), and
nothing in Camera.cpp's own include list (Android's whole list in its order, Boat.h, Stats.h, libGTASA's missing
declarations in Boat.h and mblur.h) puts both back.

**What it is** (aeea76416, logging compiler, `constants CCam::ProcessArrestCamOne`, refs=0 lines): the unused constant
temporaries are let go as 1110704128 (bucket 0), 5000 and 8 (8), 1053609165 (13), `TheText` (26 here), `TheCamera` (61),
-129 (63). `"BUSTED"` (B) matches let go first (bucket 0, newer than 1110704128) or between `TheCamera` and -129
(buckets 61 and 62); at 63 it's behind -129 and at 1-60 between 1110704128 and `TheCamera`, and both fail. A pad sweep
right ahead of 518500 (moving B and gHCM, not `TheText` or gHandShaker) with the two members in Pad.h matched at B = 61,
62 and 0 only, the same with `TheText` at 26 and at 48 (Android's include order). B is at 0 on main, so any symbol added
ahead of 518500 in Camera.cpp's unit fails it unless 59-62 come with it.

Pad.h windows on aeea76416 (N struct pads after `class CPad`, the four Pad.h units; addresses):

| function | fails at N |
|---|---|
| Camera 518500 | 1-36, 39, 41-60, 63 |
| Camera 51a740 | 2-30, 39-45, 49-52 |
| Camera 51b120 | 31-51 |
| Camera 51b850 | 5-30, 45 |
| ControllerConfig 52fe10 | 1, 3, 4, 6, 8, 10, 12, 14, 16, 18, 32-35, 38-41, 45-47 |
| Stats 55a780 | 3, 5-9, 12-17, 22-24, 28, 30, 35, 36, 38, 39, 42, 46, 47, 54, 57, 59, 62, 63 |
| Init_overlay 5bd830 | 34, 36-48 |

So all four match at 0 and 61 only; at 2 only Camera.cpp fails, and the others also match at 11, 19-21, 25-27, 29, 31,
49-53, 55, 56, 58 and 60.

Costs in Camera.cpp, measured with `il-dump.py` with the two CPad members in: Boat.h +103, Stats.h +583, both +686 (46 mod 64); Android's include list
in its order (mobile-only headers left out, ours that Android lacks after it) moves only `TheText` (26 to 48) without them,
and with them gives gHandShaker 17, B 48, gHCM 2, where 51b120 needs gHandShaker at 21-63. libGTASA's
`CBoat::NextHandlingField`/`PrevHandlingField` are +2 (carctrl.cpp reads Boat.h too), and CMBlur's seven DWARF members
our mblur.h leaves out +20 (ahead of text.h, so `TheText` moves with them).

**Try:** for Camera.cpp, read B's place among 518500's constants first: it has to move down by 2-5 or up by 59-62 with
whatever else lands. The globals the DWARF and PC's .data order put ahead of ArrestCamOne but our Camera.cpp defines
after it (`BOAT_1STPERSON_*` at 8cc494, `AIMWEAPON_*` at 8cc4a0, `PEDCAM_SET` at 8cc548, `fBaseDist`..., `fWheelCam*`,
31 data symbols, all ahead of `CARCAM_SET` at 8cc600 in .data) and the eleven the DWARF puts after it that ours has
ahead (`DEADCAM_*`, `ARRESTDIST_*_COP`, `ARRESTCAM_LAMP_BEST_DIST`, `gCurCamColVars`) would move B by +20 and gHCM by +31
(+47 with the 16 the DWARF has ahead of gHCM): not a fit with any of the states above, but the lever for Camera.cpp's
B that a header can't give.
