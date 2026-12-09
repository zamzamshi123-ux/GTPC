# 2026-11-11: CTaskUtilityLineUpPedWithCar::ProcessPed as a draft, and six inline copies

**Done.**

- TaskCarUtils.cpp (#256): `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, 5456 bytes) from Android's, as a draft.
  Every block lines up with the original's: Android's case bodies reordered to the original's layout (align, open, crawl
  out, get in, pull out, locked, close inside, get out), the zeroing of `fXBlend` and `fZBlend` moved to just before
  `if (pAnim)`, the `fMod < 10` tests written as `<` with the zero first, and `fCurrentHeading` declared at the top.
  What's left: `this` and `pAnim` take each other's registers (ebp and ebx where the original has ebx and ebp), which
  shifts the rest by the longer `[ebp]` forms; the inlined `DotProduct` for the side position multiplies in another order;
  two slots differ. It's in `config/rewritten.csv` (651888-65188d), so it's `--equivalent` once the rest matches.
- Inline copies that compiled code already calls by alias row, from the header bodies Android has:
  `CPhysical::ApplyMoveForce(float, float, float)` (4abba0, Events.cpp) and `ApplyTurnForce(float x6)` (65da70, recorded
  in Vehicle.cpp, as TaskGangs.cpp's caller is still a draft), `CTaskSimpleFight::GetAnimGroup` and `GetHitFallFlagSet`
  (4abda0, 4abdc0, Events.cpp), `CColTriangle::CalculateLighting` (59f0c0, Object.cpp, whose functions follow it), and
  `CEventHandlerHistory::IsRespondingToEvent` (4b8b90, EventHandler.cpp), with `b = false` in its `else` arm.

**Learned.**

- A condition put ahead of ProcessPed's GETIN branch test gives the original's registers for `this` and `pAnim`; nothing
  else tried moved them (declaration orders, 64 declarations ahead of the function or the file, unused locals, more member
  uses, fewer `pAnim` uses).
- `GetHitFallFlagSet`'s copy is `? true : false` (the `!= 0` gave `neg`/`sbb`). `GetNoHitFallFlagSet` as an inline is
  inlined into ComputeDamageAnim's draft in either form, where the original calls it, so it stays declared only.
- `TreatAsPlayerForCollisions`'s copy (541f70) needs a byte-wide bool that `ProcessCollisionSectorList`'s inlined use
  doesn't allow ([symptom](../decompiling.md#calls-and-inlining-calls)).
- `CVector`'s constructor has two copies (404350 and 735fc0, the second recorded in lights.cpp), so the first can't be
  recorded under the same name: the link fails with a multiple definition.
- `CMatrix::Scale(float, float, float)`'s copy (5a2e60) is a loop; Android's body unrolls fully, so it stays in asm.

**Next.** ProcessPed's register swap, starting from how the GETIN branch's condition is written.
