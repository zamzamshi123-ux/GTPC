# 2026-11-13: m1s1, merged-copies (S1) pass over six drafts and two FAKEMATCH tags

**Done:** `CTaskInteriorBeInHouse::GetInfoForPedToUse` (6750a0) matches: its last two lookups are consecutive `if`s
rather than Android's nested pair. `CTaskSimpleCarDrive::ProcessArmBopping` (642ae0) matches: the three door tests each
set `canDoArmBop = false` (1+1+1; one body, 1+2 and 2+1 are 230 bytes off), found by a small product generator over the
`||` splits. #1212 settled: in both CreateAssociations overloads only the two-copy count matches (the inverted test and
an early `continue` match too, all with two copies). #2113 stays: no assignment-in-every-path or `||` split gives the
bytes without the redundant store. AddAudioEvent (4dd4a0, six case groups split one at a time and all at once), CPickup::Update
(457410, all 64 splits of its seven-test refusal chain), CTaskComplexFacial::ControlSubTask (690fc0, probes of 1 in
every block: 8 at most against the zero's 17), KillCriminal::ControlSubTask (68e950, 0x42 bytes short on current main)
and HeapFreeBlocksNewEntry (8099f0) stay drafts, with what was tried in their comments.

**Learned:** VC6 counts copies before merging them too (symptom). A nested repeat of a NULL test can keep a member
address's temporary as one range across both calls and swap registers far earlier in the function (symptom). A
whole-function zero in a register (4dd4a0) or a recoloured `this` (457410) isn't something one more copy fixes.

**Next:** 8099f0 needs a natural statement that refers to heap but not freeBlocks in the realloc block, the loop or the
final index block (the probes' places).
