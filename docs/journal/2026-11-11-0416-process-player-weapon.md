# CTaskSimplePlayerOnFoot::ProcessPlayerWeapon

## Done

- `CTaskSimplePlayerOnFoot::ProcessPlayerWeapon` (6859a0, #264) is a draft in `TaskPlayer.cpp`, from Android's source
  and the asm. It's 4 bytes longer than the original (0x1924 against 0x1920). Its comment says what's left.
- Where the PC differs from Android:
  - There's no crosshair test, no target vehicle and no magnetize target. The melee code takes its target from the
    lock-on target if that's a ped, or else from `m_pMouseLockOnRecruitPed` when `CCamera::m_bUseMouse3rdPerson` is
    set. The stealth kill's combo is `MCOMMAND_STEALTH_KILL` (19).
  - `MeleeAttackJustDown` takes a targeting flag and returns the button: 1 is attack 1, 4 is attack 2 (attack 1 for a
    heavy weapon) and 3 is block. Ducked or not, the stealth-ready anim is blended in.
  - `GetEnterTargeting` is `TargetJustDown()` or TheCamera's byte at 0x20 (`_pad1f[1]`). The keyboard tests are
    `CCamera::m_bUseMouse3rdPerson`.
  - `CheckForTargetToPutHandsUp` is inline in the aiming branch, on the lock-on target.
  - The weapon type is read again each time, not kept in a local.
  - The first-person modes are chosen with an `if` chain, not a `switch`, and `FORCE_CROUCH_RELOAD_ANIMS` is a
    `.data` byte (8d2fe8).

## Learned

- With a `switch` on the four first-person weapons, cl builds a jump table. The original compares them in source order
  and shares the two `push 0`s and the call. An `if` / `else if` chain gives that.
- `CheckForTargetToPutHandsUp` doesn't inline as a `static` or a `static inline` function, because of its event
  objects. Written out in place, it gives the original's code. The target is loaded into a local after the fire-type
  test, inside a nested `if`.
- The original stores `m_lastLookAtEntity` once, at the end. Android's early `return` after `LookAt` gives a second
  store, and a `goto` to the last line removes it.
- `Compute3rdPersonMouseTarget`'s argument is a `bool` local set to `true`, then to `false` for a melee weapon. A
  `!=` passed straight to it gives a `setne`.
- A new declaration in a widely included header breaks the matching build, through Stats.cpp's #1259 pad and
  `CStreaming::ReadIniFile`. This held for an enumerator in `AnimManager.h`, a member in `Camera.h` and a static in
  `Weapon.h`, each on its own. So the draft uses a file-local `#define`, `_pad1f[1]` and an `extern "C"` label.

## Left

- See the draft's comment: register colouring (pWeaponInfo in edi, not ebx), a bool conversion of `WeaponJustDown`'s
  result for `ControlThrow`, and two load orders around `BlendAnimation`.
