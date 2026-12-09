# 2026-11-16: getsw, the getter sweep over the files fm5 skipped

**Done:** #2815's check was applied to the files it left out: Automobile.cpp, WaterLevel.cpp, the matched audio files,
TaskPlayer.cpp and TaskCollisionResponse.cpp. Camera.cpp was not part of it. For each matched function, the check took
libGTASA's direct `DW_TAG_inlined_subroutine` entries of Get/Is-style callees, leaving out inlines nested in other
inlines. It counted them by callee against our calls of that getter and our reads of the member the getter returns.
247 functions have such entries. Where the counts differed, or a member read sat beside a getter call, the entry's line
was paired with our line through Android's text.

**Changed (3 functions, all exact):**

- `CTaskSimpleKillPedWithCar::DamageCarBonnet` (653cf0): reads the matrix through `GetMatrix()` (inlined at 1031 and
  1037) and stores through `SetMoveSpeed` (1035). libGTASA's rows give the same form as ours, one statement in each
  branch, where Android's text has a vSpeed local.
- `CAutomobile::Render` (6a2b10): the head-light test calls `GetModelIndex()` three times (8088, and Android's text).
- `CWaterLevel::RenderBoatWakes` (6ed9a0): `pBoat->GetMatrix().GetForward()` (4601, and Android's text).

**Tagged (#2814):** in `CAESound::CalculateVolume` (4efa10), GetEmittedVolume is inlined at 743, which is the sum's
line. With the getter, in either operand order, the frame grows by 4 and 84 bytes differ. So `m_EmittedVolume` stays,
tagged.

**Not changed:**

- In `CAutomobile::ProcessControl`, the friction's `m_fBrakePedal` stays. Android's text has `GetBrakePedal()`, but
  libGTASA's load row is on Automobile.cpp's line (5501:15), not on the getter's Vehicle.h line (587), so the original
  read the member. With the getter it is 18 bytes off.
- In `GetRelativePlaybackFrequencyWithDoppler`, Android's text calls the getter, and no entry backs it. The getter puts
  the function 53 bytes off, and Service 961 bytes off.
- `CTaskSimpleSwim::ProcessControlInput` (#2193) is held by tagm. libGTASA's seven GetPlayerData entries are the first
  read of each statement group: our lines 1572, 1588, 1662, 1731, 1764, 1771 and 1794.

**Learned:** when only Android's text has the getter, the line table can still decide. A load row on the getter's
header line means the original called the getter. A load row on the .cpp line means it read the member directly. Most
of the other differences in counts are mobile-only code: OALSource, MobileSettings, the auto-aim and the phone. The
full list of sites is in the getsw near-miss notes.
