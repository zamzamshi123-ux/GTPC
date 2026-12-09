# 2026-11-15: the PedGroup-blocked header items land, with a tagged pad (hdrpad)

**Done.** I landed the four backed header items that #2665 left blocked:
- PedIntelligence.h: Android's in-class `IsPedStuckInAir`/`ClearPedStuckInAir` and `GetTaskSecondarySay` bodies. The out-of-line copies in
  Events.cpp, TaskJumpFall.cpp and EventHandler.cpp go.
- Pool.h: `GetSlot` defined after the class, as the DWARF has it (line 347).
- Camera.h: the DWARF's `PED_MAX_ZOOM_IN`/`PED_MAX_ZOOM_OUT` anonymous enums.

All four reach PedGroup.cpp ahead of `CTaskComplexSequence`'s constructor, +12 in all. 5f8180 matches only at 0 mod 64,
so PedGroup.cpp now starts with 52 `struct PedGroupPadN;` declarations (FAKEMATCH #2719, the same form as #1602's pad).
Camera.cpp needed more than the expected T/B/H shift: its FAKEMATCH #2103 top-of-file block now sits behind `gHCM`
instead of ahead of it, and `fRangePlayerRadius`/`fCloseNearClipLimit` joined it at Android's place. Camera has no new
invented symbols.

**Windows** (`/FI` sweep, shifts 0-63, mod 64), on main 54f9b6b9a and after:

| function | main | after |
|---|---|---|
| Camera 518500 | -32..+2, +4, +9..+17, +19, +27..+31 | -32..-10, -8, 0..+3, +6..+31 |
| Camera 51a740 | -17..-15, -10..+2, +18..+25 | -16..-14, -9..+3, +6..+13 |
| Camera 51b120 | -25..+17 | -32..+5, +27..+31 |
| Stats 55a780 | ..., -8..-7, -4..-2, 0, +6..+7, +14..+17, ... | ..., -10..-8, -6, 0..+1, +8..+11, ... |
| Init_overlay 5bd830 | -32..-22, -20, -4..+31 | -32, -16..+30 |
| ControllerConfig 52fe10 | -18..-16, -12..+6, odd +9..+21, +23..+31 | -22..-20, -16..+2, odd +5..+17, +19..+31 |
| PedGroup 5f8180 | 0 only | 0 only |
| shopping 49b6a0 | -32..-4, -1..+31 | -32..-10, -7..+31 |
| EventHandler 4c2610 | -32..-31, -21..+31 | -30..+24 |
| train 6f8170 | -32..-18, -16..+31 | -32..-30, -28..+31 |
| carctrl 430050, 4341c0, 435830 | -32..-29, -25..+15, +18..+31 | -32..+9, +12..+26, +28..+31 |

**Learned.**
- Camera's three functions can't all be fixed by a pad at the top of Camera.cpp smaller than 35. The Arrest function
  (518500) follows the "BUSTED" literal's number once the header symbols ahead of TheText move unevenly. The
  2026-11-14-2140 symptom now says so.
- The PedGroup pad's size is 64 minus what the headers add. A backed set of PedGroup-visible additions coming to 52
  would replace it (#2719 lists where to look).

**Next.** Stats moved +6 into main's +6..+7, so it has one value of headroom upward (0..+1 now). Camera has +3, about
what it had. A header change that Stats.cpp or Camera.cpp reads must be measured first.

Helpers: helpers/hdrpad/ (fisweep.py, possweep.py for a pad at any line of a unit, items.py, the sweep files).
