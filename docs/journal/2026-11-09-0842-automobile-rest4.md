# 2026-11-09: Automobile.cpp's six big leftovers (#273, part four)

**Done:** ProcessSuspension matches. The other five stay drafts, each much closer:
HydraulicControl 2 bytes off (same size), ProcessControl 30 bytes (same size, was 4 bytes bigger in frame and code),
ProcessAI 182 bytes (same size, was 0x5c bigger), VehicleDamage three spots (the health loss now matches), PreRender
still 0x97 bytes too big but with fewer differing blocks. Built on #1207, which landed while this was in progress.

**Learned:** most of what was left were PC's own forms rather than compiler noise: `+=` for flag bits, `a || b && (c)`
without Android's parentheses, the literal `1.0f` at some sites and `BILLS_EXTENSION_LIMIT` at others (the data check's
"is at both" message says which), double zeros, test orders, a local declared at its first use, an out-of-line
`CMaths::Abs` of the already absolute forward speed, the zero colours set once instead of in each case. One symptom
file each. What's left is x87 operand order, register choice and tail-merge placement, which moved with unrelated
edits (HydraulicControl's wheel loops flip with the Max's form).

**Next:** HydraulicControl's Max test (`test ah, 5; jp`) without flipping the loops' products; ProcessControl's edi/ebp
for fDriveForce and fFriction; ProcessAI's disabled/wrecked shared tail; PreRender's siren colours in registers.
