# 2026-11-15: SinTabel/CosTabel in radians against sprite2d, and CProjectileInfo::Update's scratch registers (wl10)

**Done:** `CProjectileInfo::Update` (738b20) 158 -> 15 masked lines (mrank), still a draft. **Not landed:** the
still-asm copies 4a1340/4a1360 (`CMaths::SinTabel`/`CosTabel` in radians), left in asm with a new reason.

**738b20.** The original copies the static `A` into `Accel`'s slot through edx before D's `Pow` call (7395c7) and
loads the slot after it; with Android's order (`Friction = Pow(...); Accel = A;`) cl loads A straight into the x87
after the call. Writing `Accel = A;` first gives the original's edx copy, and every scratch register after it turns
back: the heat seeker's collision test, the VisualForward matrix stores, the target/matrix pair in ebx/ebp, the flare's
loads and moveVec's Magnitude term order all match now (symptom 2026-11-15-0342). The molotov's `>= 2.0f` is
`!(... < 2.0f)` (`test ah, 5; jnp`, symptom 2026-11-08-1940): 17 -> 15. Retried: Android's `bool bCollided; if (!flag)
{...} else bCollided = true;` in both rocket copies, 15 -> 37. AA1's named argument locals weren't needed: no register
difference is left past the loop's top. Left: the loop's top (i * 9 kept and scaled by 4 in both addresses, i in eax),
the inlined GetRandomNumberInRange(0, 100) (Y7, unchanged), and the pads and i's reload that follow from the sizes.

**4a1340/4a1360.** Android's radians bodies (`(Int32)(Arg * SIN_TABLE_SIZE / TWOPI) & 0xff`, `+ SIN_TABLE_SIZE / 4`)
with fxEmitter.cpp's and WaterLevel.cpp's callers in radians: WaterLevel.cpp matches, 4a1780 RotateVecAboutVec is 13
bytes off as solo95 found, and sprite2d.cpp's `DrawCircleAtNearClip` (727d60) can't follow at all. The original keeps
the angle in TABLE units there: it works out `NumDegreesEachSection * DEG * (256 / 2pi)` once ahead of the loop
(727e0d-727e19, `[esp+10h]`) and the second vertex's angle is the first's table value plus that (`fadd [esp+10h]` at
727ee6), with no multiply after the add. A radians body has to multiply `(A + step)` by the table constant after the
add; cl 13 doesn't distribute it (tried DEGTORAD's form and an unbracketed product: `fadd; fmul` either way, 163-172
bytes). The binary has no table-unit copy of any sine helper (ms_SinTable bb3e00 is read only by 4a1340/4a1360,
RotateVecAboutVec, FxEmitter_c::CreateParticle, WaterLevel and sprite2d), so the original's sprite2d either indexed the
table another way or was built against a different body of the same inline (the linker keeps fxEmitter's copy, the
first). So the RotateVecAboutVec node count isn't the only block: the radians bodies need a sprite2d form that keeps
table units, and the only ones that do (a table-unit helper, or converting back to radians in the caller) aren't
natural. Not pursued further; the inliner/node-count search for 4a1780 wasn't run because of this.

**Next:** 738b20's loop top (where i * 9 comes from) and the GetRandomNumberInRange verdict.
