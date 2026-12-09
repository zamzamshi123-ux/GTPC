# 2026-11-17: CPickup::Update, the DWARF's weapon block and the colour log read pass by pass (hd1)

**Done:** CPickup::Update (457410) is unchanged at 281 (147 with registers and stack masked). This is notes only, in a
new dated note in the draft's comment.

**Learned:**
- **DWARF (locals.py, lines.py --cols):** our text already has every local and inline that libGTASA records in the
  weapon block. The locals it lacks are `ModelIndex` (dB's) and the mobile `vecOut`. From the 370 test (line 1304) to
  the end of the weapon part, the inlines are IsDisabled, WeaponForModel, HasModelLoaded, WeaponGroupSharesAmmo,
  PlayerCanPickUpThisWeaponTypeAtThisMoment, GetPedIntelligence, GetPlayerData, GetTimeInMilliseconds and CVector2D.
  On PC each of these is either inline or one of PC's out-of-line copies. So no inline boundary could end
  pPlayerPed's or tv2048's range. Lines 1285-1297 and 1307-1323 have no rows. The ARM location lists come from another
  allocator, so they can't place cl's range ends.
- **The colour log:** dec14's "103 against 127" compares two passes. Pass 2 opens with tv2048's piece (103, free: ebx).
  `this`'s pass-2 piece (91) is dropped right after it, with only ebx left. 127 is a pass-3 piece. The 370 constant
  (id 13) never comes up in pass 1, which restarts at prio -2. It's dropped in pass 2 with weight 1, and in pass 3 it's
  a weight -1 piece with free esi edi ebp, so it stays in memory.
- **Use counts:** cl brings these forms to the same IL, so each gives 281/147:
  - reading through a getter or the member directly (the model index for WeaponForModel, HasModelLoaded and the 370
    test; IsDisabled; GetPedIntelligence);
  - Android's arm order and condition after the slot test.

  So a getter-or-member choice in this block can't change a priority.
- **Wrong-program probes:** taking pPlayerPed out of the weapon part removes the [esp+1ch] spill of tv2048, but `this`
  stays in edi and 370 stays an immediate.

**Next:** this needs the pass-1 group regions per block (pk2's grphook.py, not in this checkout) to see which
pass-1 colour would put a boundary between the 370 test and the Type chain. Kit: scratchpad hd1/kit (var.py scores a
variant with `SIG=1` for this's register, 370's register and the [esp+1ch] spill; dis.py gives both sides with addresses).
