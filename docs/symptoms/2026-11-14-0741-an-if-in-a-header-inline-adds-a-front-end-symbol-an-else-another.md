# An if in a header's inline adds a front-end symbol, an else another

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: locals

**Symptom:** rewriting a shared inline's body, with the same declarations and the same code where it's called, flips
count-fragile functions in files that never call it: register swaps and global loads in another order. Seen with
CMaths::Min and Max in Maths.h. The ternary form becoming `if (v1 < v2) return v1; return v2;` flipped
`CAEPedSpeechAudioEntity::LoadAndPlaySpeech` (4e4840), `CCam::ProcessArrestCamOne` (518500), `CStats::ConstructStatLine`
(55a780) and `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180).

**Try:** count the symbols with `tools/il-dump.py`, using any global declared after the header (`s_PedSpeechSlots` in
AEPedSpeechAudioEntity.cpp). Each `if` in an inline's body adds one front-end symbol to every global declared after it,
and an `else` one more. A ternary, brackets, and a second `return` after the first add none. A local adds one, and a
static data member two. So the if-only Min and Max add 2 and the if/else pair 4. `static int zzS31a;` in Maths.h,
which adds 2 with the ternary bodies left alone, flips the same four functions. With 4, and with the definitions moved
out of the class after it, the set is `CAEPoliceScannerAudioEntity::PlayLoadedDialogue` (4e6f60, which has no pad,
#853), `CCam::Process_DW_HeliChaseCam` (51a740) and the Stats and PedGroup pads, and ProcessArrestCamOne no longer
flips. Count-fragile functions are the ones to read when choosing between bodies that compile alike.
