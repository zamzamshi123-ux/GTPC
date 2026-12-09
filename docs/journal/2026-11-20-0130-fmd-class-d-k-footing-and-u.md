# 2026-11-20: fmd, class D's members on class K's or class U's footing: ten issues' tags become notes

**Done:** I went through class D of fmb's #3296 triage (dead code, false-flag blocks, probes and always-true tests: 31
issues). Ten members aren't numbering pads. Their tagged form is the stand-in K accepts, or the plain form U accepts,
so each tag becomes a plain note. Only comments change.

- **K's footing: the PC binary proves the dead or unknown code was there, and neither binary's text recovers it.**
  - The proof is something the plain text doesn't leave: a store, a test, a held register or a frame slot.
  - Mobile has no row there (clang compiled the code out), or the function is PC-only.
  - The stand-in's text is a guess, and its note says so, as for #1233's dead `new`.
  - Members:
    - #2631: TestForBuildingsOnTopOfEachOther's position and model-index stores; rows 4740-4749 are empty.
    - #2755: ScanForCollisionEvents's store of `&m_vecMoveSpeed` and its tests, kept by Steam too; rows 3354-3358 are
      empty.
    - #2787: CTaskComplexKillCriminal::CreateFirstSubTask's model-index store; rows 1531-1534 and 1539-1556 are empty.
    - #2712: RenderHighDetailWaterRectangle_OneLayer's four Start*Waves copies, which need an escape; the rows jump from
      3495 to 3573.
    - #2552: ProcessBuoyancy's frame, where the EH alias rule needs a block with an address-taken local; rows 4827-4895
      (the splash code) are empty.
    - #2269: FireSniper's bFiredByPlayer, held in bl with no reader. Rows 2431-2440 are empty, and libGTASA's flag is
      const 0.
    - #1223: Process_DW_CamManCam's and Process_DW_BirdyCam's zero add and their double-0 tolerance test.
    - #2637: IsEnvirinmentMappingSupprted's `movzx; and` (PC-only).
    - #2647: ProcessCurrentString's second loop term. libGTASA's columns show a folded second term (the branch is on the
      `&&` column), and PC reads it again.
- **U's footing.** #2707: the constant-first loop bound in ComputeResponseLeaderEnteredCar.
  - All three loops are unrolled in libGTASA. Their headers have no row (only 1765's stores and 1770/1772's tests), so
    the spelling can't be seen.
  - cl rejects Android's spelling in all three loops.

**Left as debt:** the numbering probes, the always-true tests, the dead temporaries and the forms the evidence
contradicts. They're written up on #3296 for a ruling.

**Hypothesis 1, compiled-out debug code with a real flag, doesn't apply.** The real flags (libGTASA's
`gbDebugStuffInRelease`, `gbShowCarRoadGroups`, `CPlayerPed::bDebugTargetting`, ...) are globals. Testing one costs a
load and a branch, and every D block is code-less.
