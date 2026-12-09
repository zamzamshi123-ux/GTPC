# A DWARF local whose declaration line has no row and no inlined call was declared, then assigned later

Family: locals

**Symptom:** our text initialises a local from an expression (`CVector Dist = a - b;`, `int32 ActualIndex =
GetActualBlipArrayIndex(nIndex);`), and libGTASA's DWARF gives the local a `decl_line` with no line-table row and no
inlined call on it, while the call or operator that computes the value is inlined on a later line. Or a FAKEMATCH tag
holds a copy or an invented local that nothing in libGTASA's DWARF backs.

**Try:** declare it on its own and assign it where the inlined call's line is. An initialiser that is a call puts that
call (or its inlined record) on the declaration's line, so an empty line means the value came later. Constants and casts
can fold to nothing and leave no row either way, so the scans below leave them out. What the split costs under cl 13:

- A scalar or a pointer split this way costs nothing (CGarage::Update's PlayerVehicle, bal #3554).
- dcl (#3560) ran the rule over 8498 matched functions (1324 candidates, 151 "strong" where the initialiser's call is
  inlined on a later line) and split all 79 strong ones in files it could take, 7 CVectors among them. Every file
  stayed 0 failed: 53 splits in 48 functions landed, same bytes (Radar's ten `ActualIndex`, pickups, script4/11/12,
  PedIntelligence, TaskGangs, Weapon, Bike's `Forwardness`...):

  ```cpp
  int32 ActualIndex;
  ActualIndex = GetActualBlipArrayIndex(nIndex);
  ```

- An aggregate assigned rather than initialised costs one front-end `$T` (crG's rule,
  [11-20-0248](2026-11-20-0248-address-taken-locals-share-a-slot-only-across-sibling-scopes-and-an-aggregate-assigned-costs-one-temporary.md)),
  and that temporary can be exactly what a tagged copy stood in for. Two tags came off that way (bal, #3554).
  `CAutomobile::ScanForCrimes` (6adff0, #3473): the DWARF declares `Dist` on 9558 and inlines `operator-` on 9559,
  whose row starts at column 11, three tabs and `Dist = `. Our `FromSubtract` went:

  ```cpp
  CVector Dist;
  Dist = FindPlayerVehicle()->GetPosition() - GetPosition();
  ```

  `CGlass::WindowRespondsToExplosion` (71c1a0, #3489): `DeltaVector` and `Distance` are declared on 1634-1635, ahead of
  the `GetUsesCollision` test (1637), with `operator-` on 1640, `Magnitude` on 1641 and `operator*=` on 1644. Declared
  first, assigned after the test and scaled in place, the function matched without the invented `CVector Speed =
  DeltaVector;` copy.

The 79 dcl splits moved no bytes even where they added a `$T`, so the extra temporary decides something only where a
tag was holding one in place. Candidates whose initialiser is a macro (`SECTOR_FROM_COORD`) or plain arithmetic have
no call to place, and dcl left them; so did 19 same-byte sites where other code runs between the declaration and the
assignment's line (listed in #3560's body), which need the assignment placed by hand.
