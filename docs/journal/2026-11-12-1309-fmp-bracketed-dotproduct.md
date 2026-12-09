# Lone-call brackets: a bracketed DotProduct (fmp)

Issues #1873 #1855 #1848 #1831 #1829 #1784 #1782 #1776 #1766 #1763 #1719 #1713 #1692 #1622 #1188 #628 #732: FAKEMATCH
brackets round lone calls or operands. Looked for one header-level cause first.

- DotProduct shapes tried against 16 functions (10 that bracket the call, 5 that call it bare, the ProcessWheel draft):
  `__forceinline`, `static`, by-value parameters (each and both), `RwV3d` parameters, a result local, a member `Dot`,
  a nested three-float helper, the RW macro, each grouping of the terms, a cast, double brackets. Only the bracketed
  return (or `(float)(...)`, which compiles the same) fixes all ten bracketing functions.
- With it and the 38 call brackets removed, a full build broke 5 matched functions. LiesInsideBoundingBox and
  CAutomobile::ProcessControl matched with Android's text, IsPointBehindOccluder with its two subtractions as separate
  statements, ProcessBikeWheel with `(fBurstBikeTyreMod * -1.0f)` (found by the nveh parentheses search).
  ProcessSuspension didn't: its rhino loop's operand order needs either of its two dot products unbracketed (FAKEMATCH
  #1985, a file-local unbracketed copy).
- `MagnitudeSqr`/`Magnitude` bracketed on top: 43 / 15 matched functions changed (the 5 above included) (TaskGoTo.cpp throughout), rejected.
- Leftovers not caused by DotProduct: ImproveNearClip's three Magnitude brackets (26-33 bytes each without),
  TestLineSphere's Magnitude/MagnitudeSqr brackets (32 combinations with Android's text tried), the AESound doppler
  member arguments (16 getter/order combinations), ProcessWheel (a draft, 15 bytes with the bracketed header).
- Drafts: 9 scores went down slightly, 5 up (largest RenderStoredShadows 0.985 -> 0.950); they had been tuned
  against the old header.
- Helpers (vt.py variant runner that copies the compact exe first, hb.py full-build + matched-function fingerprint loop,
  unwrap.py/unwrapm.py lone-call unbracketers, rd.sh normalised diff): `.wt/fmp/build/fmp/`, copied to
  `/home/owner/.cache/gtasa-pc/helpers/fmp/`.
