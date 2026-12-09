# 2026-11-17: ComputeEntityBoundingBoxCornersUncached (5f1fa0) matched

**Done:** `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0), a draft at 181 bytes (5 masked
lines: two sphere-loop SIB swaps and center's `lea`), matches with four libGTASA column-backed brackets
(`bool is_tall = ((max.z - min.z) > 6.0f);` and the three LengthProj sums), Android's operand orders and DWARF's plain
`float` locals. The chained FLT_MAX stores and MainVecPerp ahead of the ABS sums are still needed and are tagged
FAKEMATCH #3005. `CCarCtrl::PickNextNodeRandomly` (42de80) was read (207 masked, 62 with registers masked) and left.

**Learned:** the SIB swaps were a mod-4 question on the array load's pointer temporary, not the induction's mod-1024
rank (docs/symptoms/2026-11-17-0516-*). The `lea` was a scheduler region edge two nodes off, which the LengthProj
brackets supply. libGTASA's columns read with the tab-as-one-column rule found all four brackets.

**Next:** #3005's two parts need rows that libGTASA doesn't have (384-388, 514-520).
