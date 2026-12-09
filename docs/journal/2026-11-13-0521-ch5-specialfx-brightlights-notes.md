# 2026-11-13: specialfx.cpp: CBrightLights::Render isn't its unrolled loops or its locals count (ch5)

**Done** (#311): nothing matched. `CBrightLights::Render` (7241c0) is still 2 bytes off (vertex 2's y sum in the
unrolled traffic-light loop loads Side's product first, where the original loads Up's). Two things the last two days'
rules pointed at were tried and are noted on it:

- the loops cl unrolls written out (2026-11-13-0356): the six traffic-light vertices one by one is 34 bytes, and either
  index loop written out is 934 to 1055, as the original keeps those as loops;
- 9 to 40 dead `int` locals at the top (1 to 8 were tried before): the same 2 bytes at every count, 6 at 20.

`CBulletTraces::AddTrace` (723750) and `C3dMarkers::PlaceMarker` (725120) weren't looked at: out of room.

**Next:** `Render`'s term order follows something other than the function's count: the pattern is vertices 0 and 1
Up, Side, Up and 2 to 5 Side, Up, Side, so the logging compiler's `commute` lines for vertex 2's y against vertex 3's
are where to look.
