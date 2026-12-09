# 2026-11-11: two dual leads, Sprite.cpp's colour drafts

**Done**
- `IsValidModForVehicle` (49b010, #71) is dual: the wheel branch falls through to the final `return false`, and the
  vehicle-upgrade loop is in an `else`. All eight combinations of (wheel branch's `return false`, stereo branch's
  `return false`, `else` round the loop) were compiled with both compilers; only this one gives Steam's layout with cl 13
  still equivalent.
- `CColStore::SetCollisionRequired` (4104e0, #5) stays equivalent. Steam's VC10 code threads the no-player path straight into
  the `SetIfCollisionIsRequired` arm, stores `entityAreaCode` before the compare, and tail-merges the two
  `ForAllMatching` calls after pushing each arm's arguments, building the `CVector2D` temporary after the join. About twenty
  sources were tried (a ternary for the callback, a function-pointer local, the store in each arm, an early return, the
  temporary as a local, `CVector2D::ConvertTo2D`, `(entityAreaCode = areaCode) == ...`, a ternary for the area code); the
  store in each arm gets the threading, but no form got VC10 to sink the temporary below the arms and merge the calls.
- `CSprite::RenderOneXLUSprite_Rotate_2Colours` (70db60) from 19 bytes off to 5 and
  `RenderBufferedOneXLUSprite_Rotate_2Colours` (70ede0) from 25 to 5, with parentheses round each Colour1's two products,
  `((a * x + b * y) + 1.0f) * 0.5f`. What's left is one swap: the first vertex's blue `movzx` against the second vertex's
  `fmul 0.5f`.

**Learned**
- The 5 bytes left in the 2Colours drafts didn't move for: parentheses anywhere else (a greedy pass over every assignment,
  whole right-hand sides included), `/ 2.0f`, splitting the scale into `*=`, the clamp's other forms (all far worse but
  the original's), `(Int32)` casts, `CRGBA`, the `Alpha` parameter in place of `col.alpha`, fresh variables per vertex,
  `float CosRot, SinRot;` as the sibling functions declare them, and 1-7 dummy valued locals (so it isn't the locals count).
- `sub_70fae0`'s frame: dropping the `vecLight` copy gives the original's 0x148, but the code then differs more; dropping
  `vecLocalLight` gives 0x140. The original copies the light direction twice, so the extra 12 bytes are elsewhere.
- `sub_710d50`: writing positions as `objVertex = v0`, passing `colourArg`'s fields, or a packed colour local are all
  further off than the draft.

**Next**
- 70db60/70ede0: the swap is inside one scheduling region (after the third `_ftol`, before the clamp's branch), so only the
  first vertex's packing and the second Colour1 are in play.
