# Android's unused declarations number the locals after them into C2's next pool

Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.

Family: order

**Symptom:** a product's operands come out in another order than the original's in one statement of a pair that reads
the same either way: `fld accelH; fmul scale; fmul fStickX` is right and the next line has `scale * accelV * fStickY`
for the original's `scale * fStickY * accelV` (`CCam::Process_FollowPedWithMouse`, 50f970, 3 bytes once its input code
was two `if`/`else` statements on `bUsingMouse`, symptom 2026-11-13-0834); or a local comes after a static in a
product where the original loads the local first (`MOVED_Z * TWEAK_MELEE_TARGETZ` in `CCam::Process_AimWeapon`,
521500). Brackets fix it and are a FAKEMATCH.

**Try:** read the `commute` lines (docs/decompiling.md, operand order) for the two operands' numbers. A global is
numbered 32-63 and a local 1-31 while the function's first 31 locals last, and from 128 up after that, so a local
comes ahead of a global exactly when it's numbered past the first pool. In FollowPedWithMouse the draft had fStickX
28 and fStickY 29; the original's order needs fStickX at 31 or less and fStickY past it. Then compare the draft's
declarations with Android's: the draft had dropped what Android declares and never uses, and each of those is numbered
when it's declared with a value or a constructor:

- `CVector vecTargetCoords, vecIdealSource;`: the unused vector is two symbols (28, 29 to 30, 31);
- `CPed *pPed = (CPed *)CamTargetEntity;`: one more (31 and the next pool's first), and the function matched with
  Android's operand order and no brackets in either arm;
- `bool bUsingMouse = false;` at the function's top, which Android declares there and never reads, is the flag PC's
  input code uses. Declared at the top or just ahead of its test it's numbered the same.

In AimWeapon, `vecIdealSource` and Android's `float fAspectR;` (unused there; on PC assigned `CDraw::GetAspectRatio()`
in the non-melee arm and divided by) took the draft from 2381 bytes to 20: the frame came right, and MOVED_Z went from
31 to the next pool. A zero for `StickAlphaOffset` at its declaration then numbers it below 32 and turns
`AlphaSpeed`'s blend round (a sum's terms are ordered by a 16-bit hash of their operands' numbers), leaving 6 bytes.

So before bracketing a product, or sweeping dead locals, put back every declaration Android has, in its place, and
look for the Android local the PC code would have used.
