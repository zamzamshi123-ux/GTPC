# FAKEMATCH cleanups, third batch

## Done

- #918: `FlashingAlpha = RadarAlpha * ((Sin(...) + 1.0f) * 0.5f);` keeps the 0.5 multiply in one expression, where
  `(Sin(...) + 1.0f) * 0.5f * RadarAlpha` loses it. With the alpha first, the brackets are what the expression means.
- #656: `CMaths::Max(0.0f, CDarkel::Status == 1 ? m_fMultiplier * 0.3f : m_fMultiplier)` in place of the two locals.

## Learned

- Brackets that change nothing in C++ still change cl's output. `(Cos(s * PI) * 0.5f) + 0.5f` stops the factoring of
  #998 where the bare expression doesn't (as #628 found for a sum), so they're no way out of a FAKEMATCH. Brackets that
  regroup the expression, like #918's, are ordinary source.

## Left

- #869, #998, #586: tried and commented on.
