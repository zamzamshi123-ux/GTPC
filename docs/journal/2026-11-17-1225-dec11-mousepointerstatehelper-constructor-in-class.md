# 2026-11-17: dec11, CMousePointerStateHelper's constructor in Pad.h's class, with the DWARF's Init

**Done.**
- Pad.h: `CMousePointerStateHelper() {}` in the class as Android's Pad.h has it (libGTASA's DWARF declares it at
  Pad.h:71), and the DWARF's `void Init();` after it, which nothing on PC calls. Frontend.cpp's out-of-class inline body
  and its FAKEMATCH (#2103) tag are gone; Frontend.cpp still emits the copy (574330). Cost +3 in every unit that reads
  Pad.h (the in-class body 2, Init 1).
- Measured with pads after the class (on 386cc55eb): the body alone (+2) fails 518500 and 55a780; +3 is the next count at
  which all four Pad.h units match, and Init is the one DWARF declaration that is exactly 1 (SetLeftAndRightInverted(bool)
  is 2 and lands at +5, where 518500 and 51a740 fail).

**Learned** (symptom 2026-11-17-1220).
- 518500's `"BUSTED"` is let go either ahead of every constant temporary (bucket 0, newer than 1110704128) or between
  TheCamera (61) and -129 (63): B at 61, 62 or 0, whatever TheText's number (26 and 48 tried). It's at 0 now, so Camera.cpp
  has no room up: any symbol ahead of 518500 in its unit fails it unless 59-62 come with it.
- Pad.h windows after this (pads after `class CPad`): all four units match at 0 and -3 only; at +2 only Camera.cpp fails
  (518500 and 51a740).

**Not done.**
- #2913's `nullsub_330` and `sub_541A60` as CPad members (+2 in Pad.h): fail 518500 and 51a740. A pad sweep ahead of 518500
  with them in matched at -5, -4 and -2 only. Nothing backed found that takes 2-5 symbols out ahead of 518500 in
  Camera.cpp alone.
- Android's Boat.h and Stats.h in Camera.cpp: +686 (46 mod 64) puts gHandShaker at 17 (51b120 needs 21-63); with Android's
  include order and the two CPad members, B 48 and gHCM 2, so 13, 14 or 16 more Camera-only symbols ahead of gHandShaker
  would fit all three. The Camera-only DWARF declarations ours lacks are CBoat's Next/PrevHandlingField (2, carctrl.cpp
  reads Boat.h too), CMBlur's seven (20, which mblur.h says PC has no storage for) and TaskPlayer.h's two CreateTask (2,
  mobile serialising): no complete set of them sums to 13, 14 or 16.
- The rest of #2103 (ColModel/ColStore, Renderer, fxEmitter, garages, Entity, Object, Placeable, Automobile, TaskAttack):
  each header body is +2 in Camera.cpp's unit among others, so each meets the same 518500 wall; not tried one by one.
- Member stubs from the candidate list: not reached.

**Next.** The globals the DWARF and PC's own .data order put ahead of ProcessArrestCamOne but our Camera.cpp defines after
it (31 data symbols, BOAT_1STPERSON_* through fWheelCam*) and the eleven the DWARF has after it that ours has ahead
(DEADCAM_*, ARRESTDIST_*_COP, ARRESTCAM_LAMP_BEST_DIST, gCurCamColVars) are the backed lever for B: +20 on B and +31 on
gHCM, +47 with the sixteen the DWARF has ahead of gHCM. Measure it with the items above that need room.
