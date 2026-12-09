# The plane generator, and drafts that a later function needs

## Done

- `CPlane::DoPlaneGenerationAndRemoval` (6cd2f0, #279) matches with Android's form: `Coors, TargetCoors` and
  `PlaneOrientation, FlightHeight` declared in each branch, and the two flight heights stored by two statements. The
  draft's comment had the original reading the orientation and height before the stores; the header changes since
  (CStreamingInfo's `int32` GetStatus among them) had already brought it to 8 bytes, the chained store and the slots.
- It only matches with `CPlane::FindPlaneCreationCoors`'s draft body compiled ahead of it, so that draft is now out of
  its `#ifdef` (still linked from asm, still `nonmatching`): FAKEMATCH #1668.

## Learned

- A function that matches under `/DNONMATCHING` and not in the matching build can need a neighbouring draft's body,
  not a header block: symptom file `2026-11-11-1412`.
- Old drafts' comments can be out of date: the bytes they list may be gone after header changes, so measure first.

## Next

- Check the area's other drafts that match under `/DNONMATCHING` for the same dependency.
