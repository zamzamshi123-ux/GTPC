# 2026-11-14: solo60, the drafts in zsrv's area (Automobile, Vehicle, Bike, Collision, carctrl)

**Done**
- Listed the drafts of the five files with `rank-drafts.py --unit` and read #273, #22, #17 and #27 and the open pull
  requests (none). Free, as their last claims were released: 6a8c00, 6aab50, 6e1a60, 6d85f0, 4165b0, 436540, 426ef0,
  42de80. Held: 430050 GenerateOneRandomCar (zsrv's steam2, 12:12). Bike.cpp has no drafts.
- `CCarCtrl::UpdateCarOnRails` (436540): 648 -> 110 bytes, 24 -> 13 in rank-drafts' count, the same size as the original. The wobble is GetIndex()
  with an `(Int32)` cast on each y sum. The asm's `sar` needs a signed sum, and the signed add stays apart from the x
  line's unsigned one. The cast's place comes from the line table's columns
  (symptoms/2026-11-14-1347). Left: Interp's fstp (a scheduler order), and DirVec2's sums taking the link before the
  seed. The commute log ranks those by C2 temporaries (link2 tv1097 over the seed's tv1084). The seed first would need
  about 61-73 temporaries fewer ahead of the wobble, and nothing natural gives that.
- `CAutomobile::ProcessBuoyancy` (6a8c00): read under the EH alias rule. `frame-model.py original` gives the
  original's packing exactly with GetSpeed's `$T` unmarked, so the original's dry-loop block wasn't the last group the
  calls outside any state see. The DWARF has no local after line 4825 that could make a later group. Not changed.
- `CCollision::TestSphereTriangle` (4165b0): its first difference is the split members' numbers. Those follow the
  whole function, and libGTASA's TestSphereTriangle is another algorithm. ProcessSphereTriangle's switch with
  vecFinalPoint is 796 against 782. Not changed.
- `CVehicle::DoVehicleLights` (6e1a60): line-diff's one real hunk is the light-status compare. The asm's `cmp al, cl`
  decides PC's order, so the line table has nothing left to say. Not changed.
- `CCarCtrl::PickNextNodeToChaseCar` (426ef0): the written-out GetRandomTrueFalse is the call again. It gives the
  same bytes, and line-diff has no hunk left past spacing. The DWARF's locals are the draft's, and the pathfind
  inlines have none, so the locals-count lead has no DWARF local behind it.
- `CCarCtrl::PickNextNodeRandomly` (42de80): Android's nesting of the first loop's link test gives the same bytes.
  Android's dead flag stores in loops 2 and 3 lower the count (292 to 284) but add an instruction the original lacks.
  Not changed.

**Learned**
- The bracketed `(DirXb * 0.01f) * Invert` lines in carctrl.cpp give line-diff hunks wherever they're live:
  SteerAICarWithPhysicsFollowPath (matched) and UpdateCarOnRails (a draft). Android's unbracketed form gives libGTASA's
  rows. cl needs the bracket's node in both, so something in the original gives that node without a row of its own.

**Next**
- The Dir bracket family across carctrl.cpp's matched functions.
- 6d85f0 FlyingControl and 6aab50 PreRender, which are free but far off.
