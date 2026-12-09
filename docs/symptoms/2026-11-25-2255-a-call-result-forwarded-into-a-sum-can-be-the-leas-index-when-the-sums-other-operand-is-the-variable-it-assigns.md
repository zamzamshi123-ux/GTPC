# A call's result forwarded into a sum can be the lea's index when the sum's other operand is the variable it assigns

Family: order

**Symptom:** a sum of a call's result, a variable and a constant compiles to `lea eax, [eax + edi - k]` (the call's
`eax` as the base) where the original has `[edi + eax - k]`, and the commute log shows the forwarded call sorting
first (`add (sub v #k) 102.x (op654 call) 803.x -> (call) (sub v #k)`). decompiling.md's "Calls in a sum" entry said
only a block cl drops late between the call and the sum stops this, and `CPlayerPed::ProcessAnimGroups` (6098f0) was
matched that way, with a second, always-true `if (bMotionHasFatAnims)` and the call's local set at the top (FAKEMATCH
#2356).

**Try:** read which variable the original summed from libGTASA's columns before steering the sum. ProcessAnimGroups'
2240 has its `&&`s at 42 and 75 after the condition's start at 5, so the first two compares are 36 and 29 characters:
`requiredMotionGroup==ANIM_PLAYER_PED` and `GetPedType()==PEDTYPE_PLAYER2`, not Android's `nGroupChoice == ...`; the
sum's `+` and `-` (2247:58, 72) fit `requiredMotionGroup = AssocGroupId(requiredMotionGroup + motionGroup -
ANIM_PLAYER_PED)` at two tabs, and requiredMotionGroup's location list is that text's exactly (Android's has a fourth
range). So the original chose the group into requiredMotionGroup itself, and the PLAYER2 test sits at one tab, with the
flag guarding the default arm as an `else if (bMotionHasFatAnims)`. With that text cl 13 gives 6098f0's bytes: the
commute line still puts the call first, but the lea comes out `[edi + eax - 36h]`. Android's `requiredMotionGroup =
nGroupChoice + motionGroup - 54` with the same operand order is 1 byte off (msc, #2356), so it's the summed variable,
not the operand order, that the lea follows here. The outer `if (bMotionHasFatAnims) { if ... else ... }` with
requiredMotionGroup summed matches too; the columns (2240 at one tab) pick the `else if`. r4d, 2026-11-25.
