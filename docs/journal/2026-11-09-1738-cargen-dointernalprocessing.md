# CCarGenerator::DoInternalProcessing (#62)

a1_1 note: one function, `6f34d0` (0x9c0 bytes, with `eh_unwind_6f34d0_3`), matched from Android's source.

## Done

- `CCarGenerator::DoInternalProcessing` matches. Changes from Android: the night test is `hours > 21 || hours < 7`
  (`ja`), the heli, plane and boat switch has no default case, the boat test checks 460, 447 and 417 in that order,
  `VisibleModel == 588` compares the field, `NumberAdjNodes > 0`, `iSetDriver = 4` comes before
  `bWaitUntilFarFromPlayer = true`, `GenerateCount < -1` (the original's `movzx; cmp ecx, -1; jge`, so it never
  decrements), and `TestCoors.z += 1.0f`.

## Learned

- One comparison against the int copy instead of the short field moved every register in the function. Look for a
  16-bit compare in the original before trying declaration orders.
- A default case that is only a reload of the `new` slot means no default in the source.
- Android's float constants can differ: check the value at the original's address when try-func reports data.

## Next

- The cargen drafts (Setup, CheckIfWithinRangeOfAnyPlayers, CheckForBlockage) are still Almamu's.
