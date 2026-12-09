# 2026-12-04: TIDYREF_NOTINWORLD and EACH_FRAME join the shared helpers (#4892, hlp1)

The report's two remaining definitions are now in Core/dma.h's shared section, the same as Android's:
`TIDYREF_NOTINWORLD(ent, ref)` is `TIDYREF(ent, ref)`, and `EACH_FRAME(value)` is `((value) * 16)`. EACH_FRAME fits
exactly at player.cpp's two flight-time stats (`CTimer::GetTimeStep() * 16.0f`). Same bytes, and every count window
holds: player.cpp isn't count-fragile, and the one literal stays one. No site uses TIDYREF_NOTINWORLD as distinct
from TIDYREF, so none is converted.
