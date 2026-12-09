# gb5: what holds the SF loop of DoTrainGenerationAndRemoval, and three drafts with the same kind of difference

## Done

- `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284) stays a draft at 76 bytes. About 30 tries, with the function
  compiled both as the drafts' build does and as the matching build would: the SF loop's distance pops y (where the
  original keeps it to the root) whatever the SF block's own code, the pads ahead of the function (0 to 63), where the
  function sits in the file or the compiler flags. What does move it is the main track's loop: with no operator- in its
  distance the SF loop comes out as the original's. Written up in
  `docs/symptoms/2026-11-11-1646-whether-a-square-pops-its-operand-follows-an-earlier-operator-minus.md`.
- A few tries each, comments updated, still drafts: `CVehicle::UpdateTrailerLink` (6dfc50, the Max kept on the x87 stack),
  `CVehicle::ProcessWheel` (6d6c00, the second DotProduct's order), `CAutomobile::PlaceOnRoadProperly` (6af420, the rear
  HeightFound kept on the x87 stack).
- Looked at and left as they are: `CVehicle::UpdateTractorLink` (6e0050), `CCollision::SphereCastVersusVsPoly` (415cf0)
  and `CAutomobile::ProcessControl` (6b1880) differ only by an integer instruction scheduled around x87 code (the
  2026-11-11-1230 family); `CCollision::ProcessColModels` (4185c0) and `CAutomobile::ProcessBuoyancy` (6a8c00) are slot
  and register numbering, as their comments say.

## Learned

- Three of these drafts (and train's) differ only in whether an x87 value is popped at its last use or kept to the end of
  its expression. In train's case it follows an earlier inlined `operator-` in the same function, not the code at the
  site, the symbol count or the file.

## Next

- A small test file with two loops of `(CVector(...) - c).Magnitude2D()` would show what of the first expansion decides
  the second's form, which might then carry to UpdateTrailerLink's Max and PlaceOnRoadProperly's HeightFound.
