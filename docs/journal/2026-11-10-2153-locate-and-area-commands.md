# The script's locate and area commands

## Done

- The locate and area commands between 486d80 and 489150 (#58) are in `script5.cpp`, from Android's source:
  - `LocateObjectCommand`, `FlameInAngledAreaCheckCommand`, `CarInAreaCheckCommand` and `CharInAreaCheckCommand` (a
    draft until now) match.
  - `LocateCharCarCommand`, `LocateCharObjectCommand`, `LocateCarCommand`, `CharInAngledAreaCheckCommand` and
    `ObjectInAngledAreaCheckCommand` are drafts, with `LocateCharCommand` and `LocateCharCharCommand`, which already
    were.
- None of the drafts is more than 19 bytes off. Each one's comment says what's left.

## Learned

- The original clears `LatestCmpFlagResult` where the stop check fails and again just before the range checks, not
  where Android declares it. Each function wants both stores in its own place: before the range tests, after the
  position is read, or, in the angled checks, after `vec1ToPed` is built.
- cl merges the 3D range check's last compare with the 2D check's, as both end in the same `fnstsw` / `test` / `jne`.
  The original doesn't. An `else IsWithinRange = FALSE;` on the 3D check keeps the two apart, which is the original's
  `je` to the switch followed by a `jmp` to the failure.
- In the angled checks, points 3 and 4 add `-DistanceFrom1To4 * cos`. The original negates the product once (`fchs`)
  and adds it to both. Neither `- (DistanceFrom1To4 * cos)` nor `+ -(...)` gives that.

## Left

- Five drafts have the same 4 bytes left: just before the highlighted area, the original loads the first float
  (`fld`) before `Do3dCheck` (`mov al`), and cl the other way round. None of these moved it:
  - `Do3dCheck` as `bool` or `Int32`, or compared to `TRUE` or `FALSE`;
  - the two calls swapped, joined into one with `?:` or a `CentreZ`, or split with a `goto`;
  - the shared corner in a local.

  `LocateObjectCommand` matches with the same code because it keeps `Do3dCheck` in `bl`.
- The two angled drafts have a similar swap: after `vec1To2`'s temporary, the original loads `TargetX4` before it
  copies the temporary's `y`. These didn't move it:
  - declaring the vectors where they're built;
  - assigning their members;
  - the statements in another order;
  - `CVector2D`'s constructor with an initialiser list;
  - the compiler's own `operator=`.

  `FlameInAngledAreaCheckCommand` matches with the same lines.
