# 2026-11-15: w12c, 6e91d0 and GetRollOffFactor accepted as tagged FAKEMATCHes

**Done**
- `CWaterLevel::RenderHighDetailWaterRectangle_OneLayer` (6e91d0) matches. #2623's `if (0)` escape of the four
  Start*Waves locals took it from 1361 to 59 bytes, in one scheduling window in the P4 block. The scheduler log showed
  the first region ending at its 81-node cap one node before `fsub P4.m_Z` (the `(P2.m_Z - P4.m_Z)` of
  DeltaCoorsYDir2Z). By the simulator's rule, with that fsub in region 1 the original's order follows: `fld; fsub; mov
  edi, eax`, then region 2 as `fmul; mov eax; mov ecx; fstp; mov [70h]; fld; mov eax, WaterLayer; sub eax, 0; fsub`.
  Region 1 held one `#615` too many: the bracket in our `invXSizeInPolys = (1.0f / XSizeInPolys)`, which Android
  doesn't have. With Android's text it matches exactly, and the escape block is the only tagged part (FAKEMATCH #2712).
  All four escapes are needed (any three give 1345-1411 bytes). Steam's VC10 copy goes against the escape, and #2712 says
  so. The block sits before `CamPos`, where libGTASA's rows jump from 3495 to 3573.
- 4eef40 = `CAESound::GetRollOffFactor` matches, emitted by Android's getter in `CAESound::CalculateVolume` (4efa10).
  CalculateVolume still matches only with the getter read into `NormalisedDistance` first (FAKEMATCH #2713). The other
  forms are listed in the issue (73 bytes in most of them). Symptom: an inlined getter used as an x87 operand is loaded
  ahead of the fsqrt.

**Learned**
- A one-node region-edge gap left over after a structural fix can come from a bracket an earlier pass added. Check our
  text's brackets against Android's before inventing anything. The sched log's `#615` nodes are cheap to count, and
  `ida/sched/kit/sl.py` and `sim.py` work on a `logging-cl.py` log once their `.wt/idasched` paths are edited.

**Next**
- #2712: what in the original took the four locals' addresses. #2713: a one-statement form for row 742.
