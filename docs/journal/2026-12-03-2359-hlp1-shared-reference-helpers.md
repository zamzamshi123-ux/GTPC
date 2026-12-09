# 2026-12-03: the shared helpers start with TIDYREF and REGREF, in Core/dma.h (#4892, hlp1)

A community member suggested named helpers for forms written out at many sites. The names are the report's: TIDYREF
and REGREF for entity references, then screen/HUD scaling, frame timing and the HUD layout. Android uses the same
names and definitions (Almamu/gtasa-android-matching#2909).

**Where they live.** They're a "Shared helpers" section at the end of Core/dma.h, the same in both projects, not a
header of their own. A first try put them in Core/Helpers.h, included from Entity.h. That one new file is one more
symbol for cl 13 to number in every unit, and it moved ProcessArrestCamOne, Process_DW_HeliChaseCam, ConstructStatLine
and PedGroup's 5f8180. Every unit already includes dma.h, and a macro costs nothing.

**No do { } while (0).** With TIDYREF written as `do { if (ent) (ent)->CleanUpOldReference(ref); } while (0)`, the
same three functions moved. Each `0` is a literal, and every literal is a symbol. Events.h's and TaskSeekEntity.h's
inline destructors expand TIDYREF in every unit that reads them. So TIDYREF is an `if` with its block, as
CLEAR_REFERENCE was, and costs nothing. Any helper that adds a literal at a site (EVERY_N_FRAMES(8) for
`!(CTimer::m_FrameCounter & 7)` adds the `== 0`'s) stays out of the count-fragile units.

**This PR:** TIDYREF replaces CLEAR_REFERENCE (88 sites), `if (p) CLEAN_UP_REFERENCE(p, pp);` (79) and
`if (p) p->CleanUpOldReference(pp);` (39). REGREF replaces REGISTER_REFERENCE (392) and the written-out
RegisterReference statements (24). Written out still: the cleanups inside bigger blocks (73 calls and 92
CLEAN_UP_REFERENCE, which stays in Entity.h for them) and the three RegisterReference calls on `this`.
