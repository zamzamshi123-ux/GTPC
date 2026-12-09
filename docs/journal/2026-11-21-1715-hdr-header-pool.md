# 2026-11-21: hdr, header-pool.py: the backed count payments of every header a fragile unit reads

**Done:**
- `tools/header-pool.py` (symptom 2026-11-21-1650-*): per header that a count-fragile unit reads, the declarations
  Android's header or libGTASA's DWARF header has and ours lacks (`add`), and ours that neither has (`drop`), with
  their costs, the fragile units that read the header, and for functions whether any libGTASA unit defines them
  (Android's `defsites.py --all`, cached in build/header-pool). It extends pay's `pool.txt` and cnt's `dwdiff.py`
  (Camera.cpp's and Stats.cpp's units only) to all 139 headers. Mobile-only names are filtered out, and so are
  removals of what PC's code or data defines, moves between headers and scope-only differences (`--all` shows them).
- `tools/count-windows.py` sweeps the four functions crU's sweep (#3697) and the order breaks added to the list:
  StencilShadows.cpp's 710d50, carai's 41da30, carctrl's 42f3c0 and streaming's 4087e0.

**Learned:** the windows on d86537224, top-of-file shifts -12..+12 (`#` keeps):

| function | keeps at |
|-|-|
| 5f8180 (PedGroup) | -4..+1 |
| 55a780 (Stats) | -10..-5, -3, -2, 0, +2, +3, +6..+8, +10 |
| 52fe10 (ControllerConfig) | -8, -7, -2..0, +4..+12 |
| 430050 (carctrl) | -12..-5, 0..+12 |
| 4e6f60 (AEPoliceScanner) | 0..+11 |
| 5bd830 (Init_overlay) | -12..+6, +8 |
| 4c2610 (EventHandler) | -12..+10 |
| 710d50 (StencilShadows) | -12..+11 |
| 518500, 51a740, 51b120, 51b850 (Camera) | joint -11..-1 with Camera.cpp's `.rdata` move below (not measured without it) |
| the rest | all of -12..+12 |

The pool's removals are thin: most of the 160 are layout members (placeholders, bitfields Android writes as a flags
word), so payments are mostly additions, and a unit that needs a negative shift has few.

**Next:** Camera.cpp's `.rdata` (862f04-862f98) needs the M16 five and the two `CAM_2PLAYER_COLSWING_*` floats
defined ahead of the `TWOPLAYER_*` tweaks (+2 ahead of "BUSTED" and `gHCM`; dat10's +5 version moved the three
`uint32` ones too, which have no data). That breaks 518500 alone, and the unit then keeps only at -11..-1. No header
Camera reads has a backed removal that the other tight units (PedGroup, carctrl, AEPoliceScanner) can take at those
shifts, and the additions reaching Camera alone are far fewer than the +53 that going round would take.
