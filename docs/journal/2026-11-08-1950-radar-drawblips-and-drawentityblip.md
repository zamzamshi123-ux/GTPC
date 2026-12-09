# 2026-11-08: CRadar::DrawBlips and CRadar::DrawEntityBlip, as drafts

**Done:** `CRadar::DrawBlips` (588050, #184) and `CRadar::DrawEntityBlip` (587000) are drafts in `src/Game/FrontEnd/Radar.cpp`: 24 and 81 bytes off out of 1968 and 3088. DrawEntityBlip is declared in `Radar.h`, without Android's widget alpha and circle size, like DrawCoordBlip. The drafts' floats and DrawEntityBlip's statics have their rows, and `build.py --nonmatching` links.

**Learned:**
- PC's DrawBlips isn't Android's. It draws the map's cursor lines (`CPad::GetPad(0)->GetLeftMouseButtonOn()`, `MousePosX`/`MousePosY` against `HUD_X(60.0f)`/`HUD_Y(60.0f)` margins, `DisplayTheMouse`, `m_field78`, `HudColour.GetRGBA(6)`). It passes the layer `c` to DisplayThisBlip as `force`, and there's no contact list. The waypoint pass passes 2.
- The original inlines DisplayThisBlip for the waypoint and calls it in the first loop. TransformRealWorldPointToRadarSpace and LimitRadarPoint are also inlined only in the later blocks, which cl 13 reproduces by itself. DisplayThisBlip is a draft, so DrawBlips can only be compared with the `#endif` around it taken away (cl inlines it then).
- The player arrow's colour is assigned in an `if`/`else`. Android's select makes the temporaries' destructor flags (`or eax, 1`/`2`) and copies the whole dword, where the original copies byte by byte through `CRGBA::operator=`.
- The map cursor's point is `CVector2D(CVector(m_field70, m_field74, 0.0f))`, as in Frontend.cpp. A plain `CVector2D(x, y)` copies y through `eax` instead of the FPU.
- In DrawEntityBlip, the zoom path's `!bBlipRemain && Magnitude() > 1.0f` return is `bBlipRemain || Magnitude() <= 1.0f` around the rest (`jp` in place of `je`). `entity_dir` starts at 0.0f and is overwritten. The index tests are `>= 0`. The runway light's counter test is `> 3`.
- The airstrip case calls TransformRealWorldPointToRadarSpace once before moving the point along the runway, and calls LimitRadarPoint at the end. Android has a discarded `ConvertTo2D` in the first place.
- PC checks `m_field45[2]` (the legend's arrow group) before drawing any arrow on the map. The searchlight's rings use `HUD_X(94.0f)` where Android has the radar widget's width.

**Next:** DrawLegend (5828a0) is still free in #184. Both drafts' notes say what was tried.
