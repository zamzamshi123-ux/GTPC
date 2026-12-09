# A search over parentheses in the gc3 area's drafts (gc5)

**Done:** five drafts matching with parentheses round a sum, difference or product: `ScanBigBuildingList` (554b10,
#167), `FxInfoNoise_c::GetValue` (4a5300) and `FxInfoJitter_c::GetValue` (4a5bb0, #78), `Fx_c::AddSparks` (49f040,
#75) and `CFont::RenderFontBuffer` (719840, #304).

**Tried, left:** the same search (each right-hand side, each simple product or quotient, each member operand of one)
on `CAutoPilot::ModifySpeed` (41b980, 13 bytes), `FindSplinePathPositionFloat` (5b2330, 12), `FindClosestPtOnLine`
(4a4880), `FxInfoGroundCollide_c::GetValue` (4a7100, 34), `AddWheelSpray` (49fb30, 10), `CEscalator::AddThisOne`
(717970, 41), five pathfind drafts (44efc0, 44f190, 44fee0, 450fb0, 44eca0), `CRope::PickUpObject` (5569c0) and
`UpdateWeightInRope` (5561b0), and `CFont::RenderString` (719b40, 20): none matched. `FxEmitter_c::CreateParticle`
(4a2580): parentheses round brightness, its product and the randoms, and Android's form of the randoms, didn't move
its `mov [esi + 34h], al`.

**Learned:** docs/symptoms/2026-11-11-1714. The search script is in the gc5 scratch folder (auto.py), not in tools/.
