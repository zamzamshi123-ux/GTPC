# 2026-11-15: cl 13's scratch-register picker, and the drafts it explains (scratch13)

**Done:** found the routine #2600 couldn't, in an annotated copy of cl 13's C2.DLL. It is the direct descendant of
VC6's local assigner (#2594): a walk after colouring (C2 `1075a204`, run from the pass `1075a093` that bytereg took for
the frame layout) gives each temporary still without a register one at its definition, through the picker `1075b5ed`.
A hook on the picker's common tail (`1075b6f8`) printed every pick with the round-robin pointer (`108955f8`), and a
replay script checked them against the rule (docs/symptoms/2026-11-15-0912). Then I applied it to the drafts #2588
names: `CPlayerPed::FindWeaponLockOnTarget` (60dc50) went from 126 to 93 bytes, and 745920, 6ee5a0 and 4c8e60 got
diagnoses.

**Learned:**
- The picker tries a preferred register, then eax/ecx/edx round robin from one pointer, then the first free register.
  Only the round robin moves the pointer, and only a function's start resets it. 1046 round-robin picks over two units
  and the tiny cases went exactly as predicted.
- 60dc50: the pool's flags load takes eax with ecx and edx busy, which resets the turn whatever came before, so the
  copy of the forward vector had to take one turn fewer. Android's `GetMatrix().GetForward()` does this: the copy's
  address is an `lea` off the matrix pointer and takes that register by preference. All three scratch spans are now the
  original's. What's left is FindObjectsInRange's `false`s from esi (known) and the loop latch's two reloads, which are
  split pieces from the colourer, not picks.
- 745920 Resolutions needs exactly one more round-robin pick at the flag test (`mov ecx, [flags]; and ecx, 1`). Every
  form tried gives a byte test whose al is made after the walk, so it takes no turn. No natural form for it found yet.
- 4c8e60's first turn follows its colouring gap: a value the original keeps in ebp is loaded into a scratch register
  here, which adds one pick. It closes only with that colouring.
- 6ee5a0 isn't mainly a rename: the original cross-jumps call tails (`jmp`) and copies CRenPar through other registers
  (0x1110 against 0x10b0 bytes).

**Next:** for 745920, a form whose flag is a dword register value rather than a byte test. Run the hook (kit in
~/.cache/gtasa-pc/ida/scratch13/kit, `rothook.py <wt> install|restore`, `chk.py <log>`) on the other drafts #2588
lists that weren't held here: 4dfe30 and 436540.
