# 2026-11-13: fmy, a FAKEMATCH pass (#2168, #2219 closed)

## Done

- **#2168, CWaterLevel::CalculateWavesForCoordinate (6e6ef0).** The reference local `float &Shading = *pResultShading;`
  is gone. Its job was the callee side of #2321's rule: a pointer parameter that is only stored through lets the caller
  RenderHighDetailWaterTriangle_OneLayer (6e8780) drop its `Shading = 0.577f` store and pack its frame 4 bytes smaller.
  Any read of `*pResultShading` does the same job, a dead read included, and a dead read leaves 6e6ef0's code alone, so
  Android's declared-and-unused `float Shad1; float Shad2;` (from its DWARF) now take the results at the end. Measured:
  Android's plain store, the MAX macro or Shad1/Shad2 left unread give 473 bytes in 6e8780; `float *` or reference
  copies, or a dead read anywhere in the body, match both; a dead read of only `*pResultHighLight` doesn't (that one is
  read already); Shad1/Shad2 as live intermediates change 6e6ef0 (102 bytes).
- **#2219, CTaskSimpleFightingControl::MakeAbortable (61dd00).** Its three collision bodies now each cast to their
  own event class (CEventVehicleCollision, CEventObjectCollision, CEventBuildingCollision). That needed a body for
  `CEventObjectCollision::GetNormal`, which Events.h (like Android's header) only declared; its siblings have the same
  inline, and no out-of-line copy of it is in the binary (EventHandler.cpp, which emits the others at 4b7f40-4b7ff0,
  doesn't call it). The extra inline moved PedGroup.cpp's #1602 pad: 42 declarations now (36-51 swept, only 42 works).
  One body with Android's pEventVeh/vNorm locals is 36 bytes off; a switch on the event type is 195.
- Measured and released with notes: #2197 (item 3: Android's spelled-out scales are 1469-1503 bytes off; the original
  keeps the size on the x87 stack after `fst` and subtracts `st(2)`, so the second use is a CSE'd expression, not a
  named local); #2303 (else-if versus a separate if gives no change, 305 bytes).

## Learned

- #2321's rule works both ways: a callee that only STORES through a pointer parameter lets its callers treat their
  local as unaliased after the call. A dead read of the pointee in the callee (an unused local's initialiser or
  assignment) is enough to stop that, and it doesn't change the callee's code.
- When a FAKEMATCH writes the same body once per type test, check whether each copy can read its own type's class.
  A missing inline in a header can be all that keeps it from being natural.

## Next

- Helpers: `/home/owner/.cache/gtasa-pc/helpers/fmy/` (lc.sh logging compile, varm.py runs variants against several
  functions at once; ONLY=<name> DIFF=1 saves a side-by-side diff).
