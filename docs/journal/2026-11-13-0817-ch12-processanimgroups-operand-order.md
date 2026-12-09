# 2026-11-13: CPlayerPed::ProcessAnimGroups, what the operand-order log says about its byte (ch12)

**Done:** nothing matched. `CPlayerPed::ProcessAnimGroups` (6098f0, #243) is still one byte off (`lea eax, [eax + edi -
36h]` against the original's `[edi + eax - 36h]`); its comment now has the logging compiler's `commute` lines for the
sum. `CPlayerPed::FindWeaponLockOnTarget` (60dc50) wasn't looked at.

**Learned:** the sum is sorted twice. The second time its operands arrive as `(sub nGroupChoice #54)` and the call, in
the original's order, and the sort puts the call first (8 registers against 1), which is the lea's base here. So the
original's order would follow from the call's result being a single operand at that sort, a value C2 hadn't
forwarded. That's unconfirmed: none of five more forms kept it from being forwarded.

**Next:** a form in which the default motion group is a value C2 can't forward into the sum (two uses that survive,
or two definitions that reach it).
