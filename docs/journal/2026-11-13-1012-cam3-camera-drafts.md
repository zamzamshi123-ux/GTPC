# 2026-11-13: cam3: Process_1rstPersonPedOnPC and Process_FollowPedWithMouse match; Process_AimWeapon's draft 2381 bytes off to 6

**Done.** `CCam::Process_1rstPersonPedOnPC` (50eb70, 37 bytes off) and `CCam::Process_FollowPedWithMouse` (50f970,
2139) match and are accepted (#26). `CCam::Process_AimWeapon` (521500) is 6 bytes off, from 2381, still a draft.
`Process_Editor` (50f3f0) and `Process_M16_1stPerson` (5105c0) were read and left as they were.

**Learned.**
- 1rstPersonPedOnPC: `HeadDiff.Magnitude()`'s squares follow a symbol count, and Android's dead
  `TargetCoors = ThisCamsTarget;` is the symbol. The turn of eax/ecx/edx was the skin clump read through
  `GetRwObject()`: read as `m_pRwObject`, as Android's Camera.cpp has it for pHandyCopPointer, the function matched
  (docs/symptoms/2026-11-13-1012-scratch-registers-one-turn-behind-*).
- FollowPedWithMouse: cam2's finding for Rocket holds here (two `if`/`else` statements on `bUsingMouse`, which Android
  declares at this function's top and never uses). The last 3 bytes were C2's numbers of fStickX and fStickY, which
  Android's unused `vecIdealSource` and `pPed` put either side of the first pool's end; with them every bracket an
  earlier pass had added to the two arms came out (docs/symptoms/2026-11-13-1012-androids-unused-declarations-*).
- AimWeapon: the same two kinds of declaration (`vecIdealSource`, and Android's unused `fAspectR`, which PC assigns)
  give its frame and the order of `MOVED_Z * TWEAK_MELEE_TARGETZ`. What's left is one `fstp` scheduled after a `test`,
  which needs the two fAimAngle arms' stores not merged ahead of scheduling; its comment has the log's lines.

**Decided.** `float StickAlphaOffset = 0.0f;` in AimWeapon's draft stays untagged while it's a draft: it's the one
initialiser of fifteen combinations that turns AlphaSpeed's blend round, and whether the original had it isn't known.
If the function matches with it, it needs a look first.

**Pins.** Neither accept moves them: on main with #2207 (37058ab8f) TheText is 29, the BUSTED string 17, gHandShaker
45 and gHCM 11 with both accepted, as before, and the three functions match. 1rstPersonPedOnPC's accept renumbers a
guard of Process_DW_HeliChaseCam (`$S31`, one alias row).

**Next.** AimWeapon's join; M16_1stPerson from its four constants' slots (Android's two stick declarations between
them don't move the slots); Editor's TargetCoors copy; the large drafts, each first against Android's declarations.
