# 2026-11-16: CTaskComplexKillCriminal::CreateFirstSubTask matches (wl14a)

**Done:** 68dc60 `CTaskComplexKillCriminal::CreateFirstSubTask` matches (it was 18 masked). Three changes:
- Android's text for the randomise block (`bProbabilityOfChase`, the positive mad-driver test with an else), which
  compiles the same as the old negated one;
- the dead model-index store from a false flag's block whose live code uses the index twice (604500's lever, #2755),
  and a `goto ReturnNull` from the random test to the else arm's `return NULL` for the layout (both FAKEMATCH #2787);
- the siren `if` moved out of the `if (pPed->m_pMyVehicle)` above it, as libGTASA's columns have it (depth 1 at
  TaskPolice.cpp:1721): the nested one jumped one byte further.

`CAEFrontendAudioEntity::AddAudioEvent` (4dd4a0) is unchanged: its draft comment now has the colour log's numbers. The
zero (weight 5, prio -52) is dropped when the 50 case's constant (weight 1, prio 18, free: ebx only) takes ebx, so
#2688's extra memory use (+1 weight) can't reorder it.

**Learned:** the late layout pass's two pulls together move a store-and-return block a long way down (symptom
2026-11-16-0536-a-goto-to-a-return-after-an-else-arms-block-lays-that-block-out-after-a-later-loop). A copy of the logging C2 with the call at 10756f31 replaced by `add esp, 4`
shows the order right before the layout pass.

**Next:** a backed form for the dead store or the goto would take #2787 off.
