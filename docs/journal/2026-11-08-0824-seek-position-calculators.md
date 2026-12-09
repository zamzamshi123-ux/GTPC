# 2026-11-08: TaskSeekEntity's seek-position calculators

**Done:**
- Matched five functions at the head of `src/Game/Task/TaskSeekEntity.cpp`, where Android has them:
  - Driving's, EntitySurface's and FixedPos's `ComputeEntitySeekPos` (6947e0, 694810, 694830);
  - `CFollowLeaderOffSets`' constructor (694850);
  - VehicleId's `ComputeEntitySeekPos` (6958f0, #267's sub_6958f0).
- Two are drafts: XYOffset's (6946a0) and RadiusAngleOffset's (6946f0).

`config/functions.csv` files 694690 to 694850 under TaskSecondary.cpp because they come before TaskSeekEntity.cpp's first labelled function. `config/matched/` records where they really are.

**Learned:**
- Both drafts are the commutative-load-order symptom, whose file now lists them.
- VehicleId's function has `CPlaceable::GetRight` inline, where this build declares it out of line. It matched through a local helper, a FAKEMATCH (#1078), with its own symptom file.
- `m_posId <= 2` had to be `< 3`: the original has `cmp 3; jge`.
- The constructor matched as Android writes it, without Android's comment, which is about clang's SLP vectorizer.

**Next:** `nullsub_420` (694690) is a bare `ret` that nothing references, so it's left in asm.
