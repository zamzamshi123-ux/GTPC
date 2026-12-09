# 2026-11-16: DrawRadar 45 -> 12 masked, DoVehicleLights measured (wl13b)

**Done:** `CHud::DrawRadar` (58a330, #185) went from 45 to 12 masked (1023 -> 59 bytes, now the original's size) with
two invented forms, still a draft: the angle split so its only use (`angle -= PI / 4.0f`) follows the `verts`
constructor, and the altimeter thumb's y written out twice in its `CRect` with no `fThumbY` local. `CVehicle::DoVehicleLights`
(6e1a60, #22) stays at 74: dead flag blocks reading plain members change no byte, and declaring `lightFxId1` where it
is used folds it as the original does but hands ebp to the constant 449 and breaks DoHeadLightEffect alone.

**Learned:** the ATan2 question wasn't whether the inliner keeps the parameters (it does, for memory arguments into a
body that calls `atan2f`), but where the body lands: a named float local with one use is folded into that use, past a
call, while the kept parameters' stores stay put (symptom 2026-11-16-0404). The `vector constructor iterator` for
`verts` is itself an inline candidate (cost 48, early 27): weighted 53 in a small test function, inlined; 1337 in
DrawRadar's cold block, kept as `??_H`, as in the original.

**Next:** DrawRadar's last 12 are the second and fourth disc quarters (left `HUD_X(40) + HUD_X(94) + HUD_X(4)`), where
the CRGBA's pushes are scheduled earlier in the original; read their `sched` lines for the region cut. Both invented
forms then need a FAKEMATCH issue if it matches.
