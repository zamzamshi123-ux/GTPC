# 2026-11-13: FAKEMATCH retries with the new rules, list B (fmx3)

**Done:** went through `nearmiss/fm-orderB.tsv` (34 issues), skipping units our open PRs touch (#2019, #2088, #2090,
and Almamu's #2063), issues they reference (#1622, #628, #1692), the closed #1848, the RenderWare ones retried under VC6
today (#1937, #1877), and those with no rule to test (#1062's unnamed packets, #1712, #712, #800/#687, #551/#908, #1803,
whose weights need the logging compiler).

- Closed with the local explained: #1191 (`CStats::DecrementStat`'s fNew, measured in a scratch unit), #941
  (`CWaterLevel::TestTriangleToGetWaterLevel`'s 1 - AlongX, multiplied in deep on the x87 stack, PR #2084's rule), #729
  (the ATan2 sites in `CPedIK`: y before x, right-to-left arguments), #836 (the interior angle, stored and pushed as a
  float local; the heading local went), #568 (`TheText.Get` before any push), #744 (the int slot local).
- Partly: #779 (PrintMessages' pText locals; the pGarage ones stay).
- Tried, not closed: #983 (Android's FORCE_PED_OUT place with the PC-only cases at all 10 positions: 165 each), #492
  (flag forms 310-339), #454's PedGeometryAnalyser sites (4-8), #1092 (31-205), #1328 (10), #1590 (2-44).

**Learned:** docs/symptoms/2026-11-13-0008. `try-func.py <scratch.cpp>` with no address compiles any file to
`build/src/*.obj`, a way round the hanging logging compiler for quick measurements.

**Next:** #551/#908 (a named CMatrix in a block passes its slot to operator=) may be the class-typed case of the same
idea; #1803's while loops need the inline weights logged.
