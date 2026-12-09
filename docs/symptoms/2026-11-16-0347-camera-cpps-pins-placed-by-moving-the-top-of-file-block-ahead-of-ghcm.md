# Camera.cpp's pins, placed by where the original's top-of-file declarations go

Family: locals

**Symptom:** a header change moves Camera.cpp's TheText (T), gHandShaker (S), gHCM (H) and "BUSTED" (B) together, and
ProcessArrestCamOne (518500) or Process_DW_HeliChaseCam (51a740) flips.

**Try:** read the four numbers with `il-dump.py`, then move the original's own top-of-file declarations (Android's
Camera.cpp:106-324; ours are spread next to their functions) to set H and B apart. A declaration moved from below
518500 to above gHCM moves H and B by one; one moved from between gHCM and 518500 to above gHCM moves H alone. Measured
on this tree with pads at a line (one run per count, 0-63):

- 51a740 matches with H at 0-2 or 7-19 (S 34), as 2026-11-14-2140 says.
- 518500 with T at 41 matches only with B at 59-62 or 0; with T at 48 it matches over a uniform shift of -2..+14. So
  the cheap way to free 518500 is a header shift that takes T into 45-62, after which B has room.

With ~CAutoPilot, AnimBlendAssociation.h's and Placeable.h's DWARF declarations and hud.h's sFilename (T 48, S 34),
moving the twelve declarations of #2103's block and the ZOOM_* and Zm* arrays (Android's top-of-file order) ahead of
gHCM put H at 13 and B at 41, and all three functions match with room (-2..+14, -6..+6, -13..+29). The HELI_CAM_*
constants (14 symbols) stay by Process_DW_HeliChaseCam: ahead of gHCM they'd put it at 27.

**Costs measured** (il-dump, every unit that reads the header): an in-class `~CAutoPilot() {}` and `~CPedDamageResponse()
{}` 6 each; AnimBlendAssociation.h's 13 body-less DWARF declarations 18 (1 with no parameters, 2 with one); Placeable.h's
six (GetReverseHeading twice, SetPitch(float), three CMatrixLinkList getters) 7; `typedef struct sFilename {...}
sFilename;` 9 in Camera.cpp and Stats.cpp (7 for Init_overlay's "DATA", which also loses its WeaponFilenames array's
declarator); conversations.h's P2PSTATE_* and onsctime.h's COUNTER_DISPLAY_* 9 in Init_overlay only (asm16,
2026-11-16).
