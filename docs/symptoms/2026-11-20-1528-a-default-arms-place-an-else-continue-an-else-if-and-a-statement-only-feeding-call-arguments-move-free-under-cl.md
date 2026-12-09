# A default arm's place, `else continue`, `else { if }` and a statement only feeding call arguments move free under cl

Family: order

**Symptom:** libGTASA's rows put a statement, an arm or a block in another place or at another depth than ours, and
you need to know whether cl 13 lets the text follow them.

**Try:** these moves gave the same bytes under a whole-file try-func, so the rows choose (unp #3601, nst #3602):

- **A switch's `default:` arm moved up.** `CStats::UpdateSexAppealStat` (55bf20): the default's row (2365) comes
  before the 0.3/0.1 arms (2371, 2378), so it went before them:

  ```cpp
  case 3:
  case 9:
      break;
  default:
      Added_Car *= 0.5f;
      break;
  case 4:
  ...
  ```

- **A statement whose value only reaches call arguments.** `Interior_c::Lounge_AddTV` (597240): `tileX`/`tileY`
  first in arms 0, 2 and 3 (rows 348 before 350, 356 before 358, 374/375 before 376/377); they only go to
  `AddInteriorInfo`. Constant stores to locals that are used later are not free
  ([11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md)).
- **An if's arms swapped with the test inverted.** `CCarEnterExit::GetNearestCarPassengerDoor` (650bb0): the back
  doors' rows (95-117) come before the front right's (125-133), so `if (BIKE || tandem) { back doors } else { front
  right }` replaced `if (!= BIKE && !tandem) { front right } else { back doors }`. This one isn't always free:
  `CTaskComplexEnterBoatAsDriver::CreateNextSubTask` (640e60) is 5 bytes off with the test without `!` and its arms
  swapped (lhd #3594).
- **`if (c) X; else continue;`** against nesting the rest of the loop body under `if (c)`:
  `IKChain_c::MoveBonesToTarget` (6178b0), twice.
- **`else if (...)` against `else { if (...) {...} }`**: `CAutomobile::FireTruckControl` (729b60). An early return
  against an if/else: `IKChainManager_c::GetLookAtOffset` (618210).
- **A whole early-return block moved ahead of the body.** `CAutomobile::UpdateMovingCollision` (6a1460):
  `if (!= CEMENT && != FIRELA) { rest } cement code` became `if (== CEMENT || == FIRELA) { cement code; return false; }
  rest`. In `CAutomobile::SetTowLink` (6b4410) the status tests' `!=`/`&&` early return became an `==`/`||` block with
  a trailing `return false;`.

A test's sense can still cost bytes where it changes the block order
([11-20-1528](2026-11-20-1528-cl-keeps-the-block-order-of-if-x-return-a-else-and-changes-it-for-the-inverted-form.md)),
and a float test's `jp`/`je`
([11-20-1052](2026-11-20-1052-cl-picks-between-row-fitting-forms-by-a-float-tests-sense-jp-or-je-after-test-ah-41h.md)).
