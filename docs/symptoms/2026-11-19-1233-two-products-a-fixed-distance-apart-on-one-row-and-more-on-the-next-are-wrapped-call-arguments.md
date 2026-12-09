# Two products a fixed distance apart on one row, and more on the next, are a call's arguments wrapped

Family: tools

**Symptom:** libGTASA has a statement's operators spread over several lines, which reads like Android's separate
statements, while Android's statements change cl 13's code. `CShadowCamera::ShadowRasterRender` (705f50): lines 551
and 552 each have two products 13 columns apart and 553 has `RwIm2DGetNearScreenZ()`; Android's four `*=` statements
are 115 bytes off from +5f. `CPedGeometryAnalyser::ComputePedShotSide` (5f13f0): 151's x operand sits right after
`\tCVector2D vec2DPedDist(` and 152 has the y one; Android's assignments one at a time are 61 bytes off from +9.

**Try:** our one statement, hand-wrapped where the rows break it (#3425); 13 columns is `vx[0].x * crw, ` from one
`*` to the next. Both went to 0 hunks with the bytes kept:

```cpp
Im2DRenderQuad(vx[0].x * crw, vx[0].y * crh,
               vx[1].x * crw, vx[1].y * crh,
               RwIm2DGetNearScreenZ(), recipCamZ, 0.0f);

CVector2D vec2DPedDist(ShotOrigin.x - ped.GetPosition().x,
                       ShotOrigin.y - ped.GetPosition().y);
```

A constructor's arguments wrap the same way. Unlike a continuation at the statement's indent plus four
([11-14-0548](2026-11-14-0548-continuation-line-columns-give-a-multi-line-statement.md)), these lines line up under
the call's bracket.
