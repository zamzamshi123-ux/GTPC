# A DWARF reference local the text lacks can replace a pad, and getters after the sensitive point are free

Family: tools

**Symptom:** a matched function keeps an unused valued local (a #2518 pad) or reads members directly where Android
calls inline getters (#2193), because the count of C2 symbols ahead of one statement decides an operand order there.

**Try:**

- **Restore the DWARF's own locals that have no location, references included, before you accept a pad.** In
  `CWaterCannon::PushPeds` (7295e0), libGTASA declares `const CVector &vWaterSpeed` and `vWaterPos` (373/374, no
  location) in the hit block. With them declared and passed to `CEventHitByWaterCannon`, as Android's text has it, the
  squared distance's x term comes out right with no pad. The pad's note said "any count but a multiple of four", and the
  two references are two. Reading vWaterSpeed in the pushes as well puts the code off (332 bytes). The columns can't
  choose that spelling, because the push constants' names are unknown, so the bytes choose.
- **Take the column orders of the lines you touch while you're there.** libGTASA's 385 has the outer `*` at 48 and the
  inner one at 77, which gives `k * (k * speed - move)`. 387's `fPush` is at 11 and its `*` at 17, which gives
  `fPush * speed`. 390 is 385 less `float `, column for column, so both lines are spelled alike. That rules out any
  form that writes one through the reference and the other through the array.
- **Test getters one read at a time, in source order.** In `CTaskSimpleSwim::ProcessControlInput` (688a90), only the
  four m_pPlayerData reads ahead of the 2-player dot product change it. Each of the ten after it, and all ten
  together, take Android's GetPlayerData() with the same bytes. So a tag that says "with the getters the sums
  reorder" usually covers only the reads ahead of the sum.
- **A block-scoped DWARF local is worth moving even when it's neutral.** CHeli::ProcessControl's pSearchLightTarget
  belongs in the search light's block (210). KillPedWithCar's fScale statics go in the DWARF's order (741-744). Both
  give the same bytes and leave the pads as they were, but they are the original's declarations.
