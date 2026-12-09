# A used-local payment is still a pad when its locals are there only to be counted: used once, unknown to the DWARF, and noted as the mechanism

Family: locals

**Symptom:** a pad of unused locals was paid with used ones and its tag removed, as in
[11-24-0731](2026-11-24-0731-cl-13-pads-of-unused-locals-count-locals-not-positions-so-n-used-locals-naming-values-the-code-already-computes-pay-them-anywhere-in-the-function.md),
with the same bytes. But there are a dozen or more of the new locals, each read once where the text read the member
or the call before. libGTASA's DWARF has none of them, and the function's own note says the count is what makes it
match.

**Try:** tag it again. Under the maintainer's 2026-11-24 "Readable is enough" ruling
([CONTRIBUTING.md](../../CONTRIBUTING.md)) a pad stays tagged, and spreading it over the body doesn't make it readable.
A used local pays a pad only when it's something a person would write: it names a value the code computes, it's used
where that expression was, it has the value's natural type, and ideally it's a DWARF or Android local. Put the tag at
the head of the function's comment block (`// FAKEMATCH (#N): a count pad spread over the body ...`) and list the locals
there, so a reader can tell them from the real ones. The code stays as it is. aud44 (#4070) did this for two of pad2's
(#4067) payments, comment only (train.cpp:807, carctrl.cpp:4435). Putting a tag back on an over-claim isn't a trade.
aud44 also changed #4067's `Closes` lines for the two issues to `Refs` before it merged, so they stayed open.

- `CTrain::DoTrainGenerationAndRemoval` (#2101): 21 used locals in place of 20 unused ones. Its note said "with 20 to
  24 locals more than the bare text". The DWARF's locals are the text's: CamFromTrackToCreateTrain, Dist, SearchFreq,
  bPlayerNearStation, S, bAllFarAway, bTrainPresent, VehPool, i, pVehicle, pTrain, pNextWagon, pCarriages, bAllInMem,
  Center, TrackCoors, PreviousNode, pEngine, NewSpeed and MaxSpeed. Some of the new ones aren't what a person would
  write. `int32 PoolSize = VehPool.GetSize(); int32 i = PoolSize;` exists only to copy (train.cpp:861-862). `TimeNow`
  (train.cpp:820) is used only in the first timer test and `PreviousTime` (train.cpp:852) only in the second, and each
  test reads the other value through CTimer again.
- `CCarCtrl::PickNextNodeToFollowPath` (#2104): 11 used locals in place of 11 unused ones and an increment. The DWARF
  has only Link, FromNode, CurrNode, LanesToChooseFrom, New/OldDirX/Y, Old/NewLaneOffset and pNode.
  `NumPathNodes` and `NumPathNodesLeft` read the same member twice (carctrl.cpp:4463, 4473).
  `Int32 TimeToGetToNextLink = MAX(member, 10); member = TimeToGetToNextLink;` (carctrl.cpp:4583-4584) and
  `UInt8 SpecialFunction = pNode->SpecialFunction;` (carctrl.cpp:4590) name nothing new.

**Borderline, judged readable and left untagged:**

- `bool bWanted` in `CHeli::ProcessControl` (Heli.cpp:297) is one natural bool naming the test it guards. It's used
  once, but that's a common style.
- `bPhysicalStatic` and `fSmashImpulse` in `ApplyCollision(CPhysical *)` (Physical.cpp:2408, 2490) are both used
  once. `ObjectDamage` just below works out `fSmashMult * fImpulseMagnitudeA` again rather than using the local
  (Physical.cpp:2493). Passing `fSmashImpulse` there makes ApplyCollision differ from +2a3, and 3 functions fail, so
  the tidier form isn't available.
- In `CRope::Update`, the x sway stays inline while the y sway gets `fSwayY` (Ropes.cpp:573). A matching `fSwayX`
  changes 17 bytes at +1cd, so the asymmetry has to stay.
- stw's `float fRecoverRate = 1.0f;` (#4064, PlayerPed.cpp:2663) is a named rate passed to both recovery calls.

None of these four functions' new locals is in libGTASA's DWARF either (doc44 checked with doc38's `bvloc.py`), so a
DWARF local isn't required. What made the two pads was the number of used-once locals together with a note that the
count is the mechanism. Fewer locals with a natural reading pass.
