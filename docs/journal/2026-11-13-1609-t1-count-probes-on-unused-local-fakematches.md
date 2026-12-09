# T1 count probes on the unused-local FAKEMATCHes

## Done

- `CEntity::PreRender` (535fa0, #2099): the four unused locals are gone. Folding Android's `pGeom` local (a member read
  through RpAtomicGetGeometry) matches. Still tagged #2099, since Android names the local.
- Probed #1153 (5435c0), #831 (707b40) and #1270 (71afc0) with the logging compiler's `commute` lines. Three dummies at
  the END of each function give the same numbers and the same order as three at the top. So the count is the whole
  function's named valued locals, not only those ahead of the statement, as the issues had said.
- `CRope::Update` (557530): 1 to 16, 24 and 32 initialised dummies give 54 to 71 bytes against 58, and the two operand
  orders don't move. Its gap isn't the local count.

## Learned

- The front end's reference temporaries (`$T` for an inline's reference arguments) are numbered after all of the
  function's named locals, wherever those locals are declared. That holds in the first pool too, not only for the
  inliner's late temporaries (T1).
- The hashes keep the number mod 4 or mod 8, so a count of +k works the same as k minus the period. Removing one named
  local can stand in for 7 unused ones (535fa0: 4, 7 and 12 work, and so does -1).
- In 707b40 the original computes `bIsPlayer` with `sete` and stores it before comparing the pointers again. So the
  local is real, and it can't be the -1 that #831 needs.

## Next

- #1153 needs +3 or -5 (mod 8), and #831 and #1270 need +3 or -1 (mod 4), in named locals or front-end temporaries
  anywhere in the function. No Android local is missing from any of them.
- #2101 (6f7900) goes by C2's late split-member numbers. With its 22 locals the SF loop's Magnitude2D has x $669 and
  y $950, and without them x $743 and y $928. Android's forms don't help: the station loop as a `for`, the
  CamFromTrackToCreateTrain defaults and `pTrain` declared in the `for`, in all 8 combinations, are 76 to 1525 bytes off
  (76 with none of them).
- #2104 (427740) wasn't worked: ddiff and the unused-locals screen had already covered its Android locals and its
  inlines' locals.
