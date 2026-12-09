# 2026-11-12: tiny gaps in the Vehicles/Control drafts freed by #1890 (tinyV)

**Done**
- Matched (4): `CVehicle::UpdateTrailerLink` 6dfc50 (the squared length and the time step's Max in locals ahead of the
  test; PC's forward test is -0.3f), `CCarCtrl::JoinCarWithRoadSystem` 42f5a0 (Neighbours counted before ClosestDistance
  and SecondClosestNode are set; found by gp3b gen.py's `move`), `CVehicle::AddWheelDirtAndWater` 6d2d50 (the in-water
  spray returns at once) and `CCarCtrl::PossiblyFireHSMissile` 429600 (Magnitude as #2019 writes it; FAKEMATCH #2081).
- `CVehicle::DoSunGlare` 6dd6f0 matches as a draft (both 2D vectors filled before either is normalised, Magnitude as
  #2019 writes it and a bracketed `2.0f / DistToCar`; FAKEMATCH #2081) but stays a draft: compiling it needs its
  Vehicle.h declaration ungated, and after main's latest merges that one symbol flips Process_DW_CamManCam (51b120),
  which now has no headroom upwards. Moving Camera.cpp's CHandShaker block one symbol earlier fixes it (measured with
  helpers/cntfrag/nsweep.py), but editing Camera.cpp was refused here, so that's left to the maintainer.
- `CWaterLevel::CalculateWavesForCoordinate` 6e6ef0 matches on its own with Android's
  `DotProduct(CVector(0.577f, ...), *pNormal)` highlight but stays a draft: compiling any body of it changes its caller
  RenderHighDetailWaterTriangle_OneLayer (6e8780).
- Left, with notes on top of their comments: 6cf1a0, 6dbce0, 6de880, 6af420, 6a8c00, 425b30.

**Learned**
- docs/symptoms/2026-11-12-2235-a-value-left-deep-on-the-x87-stack-is-a-named-local.md
- docs/symptoms/2026-11-12-2235-an-early-return-after-a-call-orders-its-this-push.md
- docs/symptoms/2026-11-12-2235-a-visible-callee-body-repacks-its-callers-stack.md
- docs/symptoms/2026-11-12-2235-2019s-magnitude-matches-two-more-drafts.md
- A sandboxed `ps`/`pgrep` can't see the unsandboxed tool runs, and `pgrep -f <pattern>` matches its own shell: wait on a
  run's output file instead.

**Next**
- Once #2019 is on main, #2081's two sites go back to `.Magnitude()`.
- 6e6ef0: the callers' source (where Shading and HighLight live) is where the original must differ.
