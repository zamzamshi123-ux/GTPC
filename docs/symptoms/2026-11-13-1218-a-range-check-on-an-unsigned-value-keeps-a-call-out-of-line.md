# A range check on an unsigned value keeps a call out of line

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original calls an inline (`IsMissionAudioSampleFinished`, `CGeneral::GetRandomNumberInRange`) at a site
where ours inlines it. The logging compiler's `weighted` is just under `inlT` (74), and the asm has no extra test on the
call's path. Earlier fixes used an always-true test (`if (Slot >= 0)` on a `UInt8`) to add a level.

**Try:** a range check that states both bounds: `if (Slot < 0 || Slot >= 4) return;` (PreloadMissionAudio 4ec190, 67 ->
84), or an else-if arm that states its own range, `else if (m_status < 50)` after `>= 75` and `>= 50` (FurnishBedroom
593fc0, 61 -> 86). cl folds the half that's always true or false, so no code is left, but the inliner's frequency estimate
still counts it as one more level of test on the path. Every bound form tried gave the same score, so take the one that
reads most naturally.
