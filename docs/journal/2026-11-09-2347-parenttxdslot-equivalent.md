# CTxdStore::GetParentTxdSlot, streaming.cpp's copy, as equivalent (#9)

**Done:** `CTxdStore::GetParentTxdSlot` (408370, labelled `getTXDEntryParentIndex`), the inline copy streaming.cpp emits,
is recorded as equivalent: the crack moved it, and the only difference is its `cmp byte ptr [edx + eax], 0`, base and
index swapped.

**Learned:** two near misses wait on Stats.cpp's #1259 count rather than on their own source:
`CCheat::IsPopulationCheatActive` (407410, #10) and `CPad::Initialise` (541d90, #38). Each matches alone, but the header
change it needs moves `CStats::ConstructStatLine` by 3 bytes (symptoms, `an-unused-inlines-body-flips-stats-cpp`).

**Left:** the rest of #9, as before.
