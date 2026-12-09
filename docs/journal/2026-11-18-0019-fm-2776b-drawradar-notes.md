# 2026-11-18: fm-2776b, CHud::DrawRadar (58a330) FAKEMATCH cleanup (notes only)

**Done:** took #2776 back up and tried forms for all three tagged parts of `CHud::DrawRadar`, checking each with
`try-func.py`. None drops a tag, so the source is unchanged except a dated line in the function's comment.

**Learned:**
- **Disc brackets.** The fourth quarter can take the same half-size brackets as the other three and still match, so
  the halves can be bracketed in every quarter. The node counts then fit a simple model. Call the half brackets `h` per
  quarter (after the second quarter's `fmul 0.5`), near lefts `lA` (first, third), far lefts `lB` (second, fourth),
  near tops `tT` (first, second) and far tops `tC` (third, fourth). The constraints are `lA + lB + 2 tT + h = 3` and
  `2h + lA + tC = 5`. With `h = 2` the only solutions are the current near lefts, or the far lefts plus the far tops
  bracketed whole, and the second one matches too (predicted before trying). `(HUD_X(40.0f) + HUD_X(94.0f)) +
  HUD_X(4.0f)`, the same for the far top, and a bracketed `(RsGlobal.screenHeight - HUD_Y(104.0f))` all make the
  function 0x10 bytes longer, so a macro for the radar's right or bottom edge isn't it either.
- **Roll angle.** The original has the matrix reads stored before `??_H`, then `fpatan; fchs; fsub PI/4`, so the text is
  `-ATan2(...) - PI / 4.0f` (not Android's `-PI / 4.0f - ATan2`, which would be an `fsubr`). The one-statement form
  ahead of verts, the same assigned after verts, `angle - PI / 4.0f + i * HALFPI` in the loop, and a named
  `a = angle + i * HALFPI` in the loop all give 0x6f6 bytes with the fpatan before the constructor.
- **Thumb.** An `fThumbY` local is 0x700 bytes. Filling a `CRect` field by field (left first, top from bottom + 2) is 4
  bytes longer, from the default constructor's `Init`.

**Next:** the second bracket placement (halves everywhere plus far edges) is a more regular rule than the current one,
but still invented. Switch to it only if something backs the far edges, such as a macro whose body is the three-term
sum in brackets.
