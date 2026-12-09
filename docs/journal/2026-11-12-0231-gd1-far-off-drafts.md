# gd1: the far-off game drafts in Peds, Task, Vehicles, World and Physics

**Done:** measured every game draft with `report.draft_scores`. Only six drafts in this area score under 0.5. Four of
them are held by others: WaterLevel.cpp's sub_6eb810 and sub_6ecf00 (#287, zyqvolt), TaskCollisionResponse's sub_653b40
(SalihOPP), and PedGroup's ComputeScriptCommandTasks (5f7800, zsrv's n5a). The other two are World.cpp's
TestForBuildingsOnTopOfEachOther (563950, 0.30) and Physical.cpp's ApplySpringDampeningOld (544100, 0.34), which already
gives the original's bytes in full. 544100 can't be accepted because config/functions.csv splits it in two (544100 and
544144), and that file is outside what this pass may change. So the pass went on to the free drafts from 0.5 to about
0.66: AddToPopulation (614720, 0.55), ComputeAvoidSphere (672080, 0.61), FightStrike (6240b0, 0.63) and
ComputeRouteRoundEntityBoundingBox (5f3dd0, 0.66).

- FightStrike: the ped's bound-centre distance is Android's `(...).Magnitude2DSqr()` again. The draft wrote it out
  because Vector.h had no Magnitude2DSqr when it was written, and it has one now. That took it from 1067 bytes differing
  to 988. What's left is the frame's order and two registers swapped.
- ComputeRouteRoundEntityBoundingBox: the first loop is as Android writes it (`DotProduct(...) + ds[i]`). Its bytes
  don't change. The rest is the frame.
- The others are unchanged, and their comments now say what was tried.

**Learned:**

- A callee is turned down before scoring (`early=-1`) for its size alone. A plain 800-cost function gets it and a
  390-cost one doesn't. A `CVector` by value doesn't stop inlining. A `new` stops it only when the caller has no EH of its
  own. So PlaceCouple's inlining in AddToPopulation wasn't the inliner's choice
  (docs/symptoms/2026-11-12-0229-a-big-callee-is-turned-down-before-scoring-whatever-its-eh.md).
- Dead stores to locals the original never reads come back once those locals' addresses go to a call in a branch that's
  only dead after optimisation (`bool bDebug = false; if (bDebug) ...`). Two such locals in nested scopes don't share a
  slot (docs/symptoms/2026-11-12-0229-dead-stores-come-back-when-the-locals-address-goes-to-code-cl-drops-later.md).

**Decided:** no FAKEMATCH forms were kept. The debug-flag forms for 563950 don't match, and nobody would write them.
The bracketed DotProduct in 5f3dd0 gained one byte, so it wasn't worth tagging.

**Next:** 544100 only needs its two functions.csv rows merged into one (0x180). Then it can be accepted as it stands.
