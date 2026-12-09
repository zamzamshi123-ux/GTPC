# 2026-11-12: na6, the six closest drafts in Peds, Task, Interiors and Event

**Done:** measured all 57 `nonmatching` rows of those four units with `try-func.py --flags /DNONMATCHING`, and took the
six closest that nobody held: `CPlayerPed::ProcessAnimGroups` (6098f0, 1 byte), `CTaskComplexFollowNodeRoute::
CalcGoToTaskType` (66ebe0, 1), `CPedAttractorManager::IsApproachable` (5ea220, 2), `CPedGroupIntelligence::Process`
(5fc4a0, 2), `CCover::Update` (6997e0, 6) and `CPedGeometryAnalyser::GetIsLineOfSightClear` (5f5a30, 16). 639530 and
62df20 (3 and 7 bytes) were zsrv's at the time. None matches; each draft's comment now says what was measured.

**Learned:** the valued-locals count (2026-11-09-1505) needs full 0-to-63 sweeps. CCover::Update matches with 26 or more
dead `int zzN = 0;` locals and with none of 0 to 25: a threshold, which 1-to-8 probes could never find. In cut-down
copies the count is per function (file-level declarations don't move it, though they move the listing's symbol
numbers), dead locals only count ahead of the expression, used ones anywhere, and inline parameters not at all. The
two leas and 5fc4a0's missing jump thread don't follow the count, and nor do 5f5a30's dot products. IsApproachable's
fDot comes out exactly as the original's in a cut-down copy (Android's plane form, DotProduct(n, w), +7 to +9 locals),
but in the real function no count of probes, at the top or just before fDot, reaches it. For the lea, every spelling
tried keeps a local held across a call as the index; only a local loaded after the call becomes the base.

**Decided:** no probes committed: 26 dead locals are a FAKEMATCH with no natural reading, and the brief says not to bend.
The six stay drafts, with the measurements in their comments and the method in docs/symptoms/2026-11-12-1540.

**Next:** for CCover::Update, find what in the original adds 26 or more valued locals (the inlined
`CPtrListDoubleLink::Add` is the first suspect; a `__forceinline` copy changes other code). For IsApproachable, a sweep
of two probe positions at once (top and before fDot) on the plane form.
