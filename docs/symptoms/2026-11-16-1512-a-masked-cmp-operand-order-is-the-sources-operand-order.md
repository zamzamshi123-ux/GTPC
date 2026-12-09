# A masked `cmp`'s operand order is the source's, and an inlined operator's columns say which side is `this`

Family: order

**Symptom:** with registers and esp slots masked, a draft still has `cmp word ptr [mem], R` where the original has
`cmp R, word ptr [mem]` (or the other way round), at the inlined `==` or `!=` of a small struct.

**Rule seen:** cl 13 keeps the source's operand order in an equality compare: `a == b` with `a` in memory gives
`cmp [a], reg`, and with `a` loaded gives `cmp reg, [b]`. It doesn't swap them, though equality commutes. So the
order shows which side was written first.

**Try:** write each compare in the original's operand order, and back the form with the columns: for an inlined
member operator, libGTASA's `lines.py --cols` puts the operator's own columns on the loads. In pathfind.h's
`CNodeAddress::operator==` (line 128: `Region` at 63, `Other.Region` at 79), the load with column 63 is `this` and the
one with 79 is `Other`. In `CCarCtrl::PickNextNodeRandomly` (42de80):

- 128:63 is on the link's `ldrh [r0, #4]`, so the loops' test is `FindLinkPointer(TempLink)->Node1 == CurrNode`
  (Android's text). The draft had `CurrNode == ...->Node1`, which gives `cmp R, [ecx + 4]` where the original has
  `cmp [ecx + 4], R`.
- 129:79 (operator!=) and 128:79 are on `ldrh [r3, #0x398]`, the vehicle's NewNode, so the tests are
  `FromNode != pVehicle->AutoPilot.NewNode` and `FromNode == pVehicle->AutoPilot.NewNode`. Android's text has NewNode
  first. The original's `mov ax, [esp + 18h]; cmp ax, [esi + 394h]` agrees with the columns.

These two orders took the masked count from 282 to 272. The masked diff shows every such compare at once, and the
columns settle each one without a sweep.
