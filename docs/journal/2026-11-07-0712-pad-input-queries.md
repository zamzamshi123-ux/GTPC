# CPad's input queries from the binary

#38: Android's Pad.cpp reads its touch library, so almost nothing there carries over. PC's input queries were written from the asm,
with Android's names for the members and StartShake's shape. The members from 0x108 to 0x130 follow Android's order, and the
functions agree with it where they use them.

Most of them are a switch on Mode with a table, where each mode has its own statement. Two symptoms cover what made them match.

Three are drafts: GetBrake and GetAccelerate (the registers of a mask) and MeleeAttackJustDown (the original calls
ButtonTriangleJustDown where we inline it).

Left: GetWeapon, WeaponJustDown, GetDisplayVitalStats, StartShake_Train, the look and aim functions from 540bd0 on, ClearMouseHistory,
Update, UpdatePads, Clear, EditCodesForControls, CKeyboardState, CControllerState, the mouse state and the small inline copies. The
functions from 744d50 on (InitUserDirectories, psWindowSetText and so on) are in this chunk's list but look like skeleton code.
