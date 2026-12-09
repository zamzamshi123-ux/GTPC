# A position copied in each arm of GetPosition's test is the other branch's copy written member by member

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: flow

**Symptom:** `if (p) v = p->GetPosition(); else v = other;`. The original copies the position separately in each arm
of GetPosition's matrix test (`mov edx, [ecx+30h] / lea eax, [ecx+30h] / mov ecx, [eax+4] / mov [v.x], edx / mov edx,
[eax+8] / jmp` and the same again from `[eax+4]`), loads `other`'s three members straight into eax, ecx and edx, and
stores y and z once where the three paths meet. The draft selects a pointer, copies through it once, and stores all
three members in both branches; its `else` copies through `lea eax, [esi+19Ch]`. `CCam::Process_Editor` (50f3f0), 824
bytes, and nothing done to the GetPosition branch changes it.

**Try:** the branch to change is the other one. `TargetCoors = Source;` copies through a pointer, which takes eax, so
its members come in ecx, edx and eax and its two last stores aren't the position copy's (`mov [y], ecx / mov [z],
edx`). Written member by member (`TargetCoors.x = Source.x + 0.0f;` and so on, or without the zeros: cl drops them)
the loads are eax, ecx, edx, the two stores are the same as the other branch's, cl sinks them into the join, and the
position copy, now four instructions and a jump, is small enough to be copied into each arm of the matrix test (the
block log: `merge sunk n=2 lines 1406-1406`, then `copy L109223@1406 for jmp@1406 cost=17 limit=20 call=0 -> copied`;
with all three stores still in it the block is over the limit of 20). Android
has `TargetCoors = Source; TargetCoors += CVector(0.0f, 0.0f, 0.0f);` there, which is where the zeros are from: clang
keeps the adds, cl folds them, and with the vector form cl still copies through a pointer (260 bytes). So when a small
block is duplicated in the original and shared in the draft, look at what stops its tail merging with its sibling's:
the sibling's registers.

The same function: `Alpha += YValues * 0.017453292f / 50.0f;` is one multiply under cl (it folds the two constants) and
two in the original. Any bracket between them keeps them apart; `DEGTORAD(YValues) / 50.0f` is the file's macro
doing it. `DEGTORAD(XValues * 1.5f) / 19.0f` is three multiplies, as the macro brackets its argument, so Beta's 1.5
degrees needed brackets of its own (FAKEMATCH #1766).
