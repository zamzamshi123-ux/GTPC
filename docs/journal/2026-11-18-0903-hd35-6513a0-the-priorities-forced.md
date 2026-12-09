# 2026-11-18: hd35, 6513a0: the priorities forced (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I tested
hd25's theory by forcing it. A scratch copy of the logging cl 13 C2 got a hook on the allocator's sorted insert
(107270f9) that sets a range's priority or order from environment variables. A second hook logs the priority pass
block by block (10725dc4 and the three places that change a priority). Both ran on Android's plain getters at both
sites (67/64 stock). The draft's notes have the numbers.

**Learned:**
- The theory is right and complete. With the water pointer forced from 9 to 13, the gravity pointer from 12 to 13 and
  pAnim from 30 to 31, the function is 0 lines and 0 bytes off, with nothing else changed. pAnim at 30 with order 416
  works as well as 31.
- Each is needed to the point: any one left a point short gives 7 or 10 lines off. The other route works too: the
  exception state's tv0 at 9 or less, with pAnim at 31.
- Block by block, the water pointer gets 4 in each arm of fMinHeight's GetPosition select (2 ranges each) and 4 in its
  use block, and loses 3 to the GetRight select it lives through. So it needs one more range in each def arm, or two
  in the use block. The gravity pointer gets 4 in each of its three blocks, so one more range in any of them is
  enough. tv0 gets 7 in each of the two CMatrix blocks.
- Nine source forms swept with the logs: none raises any of the three without changing code (symptom 2026-11-18-0903,
  which also has the hooks).

**Decided:** notes only, as nothing was found that supplies the points. The hooks are scratch tools: nothing they gave
was applied.

**Next:** a source that puts one more class-0 range in each arm of the water GetPosition select, and one in the
gravity else arm. Or a source that takes two ranges out of each CMatrix block, for the tv0 route. Plus pAnim's point.
The hooks are in hd35's scratch folder (`c2/hook35.py`, `c2/blk35.py`, `sweep35.py`), so each candidate is one compile.
