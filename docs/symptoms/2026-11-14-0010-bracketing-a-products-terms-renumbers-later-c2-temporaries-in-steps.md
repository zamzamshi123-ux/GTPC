# Bracketing a statement's products renumbers C2 temporaries in uneven steps

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a commutative float sum that reads two members through strength-reduced pointer temporaries (`fld [ecx];
fadd [ecx-4]` against the original's `fld [ecx-4]; fadd [ecx]`) turns round after a header or statement change elsewhere
in the function. The `commute` log shows `add [tvA+0] ... [tvB+0]`: each operand ranks `(n mod 4) * 4000h + 8`, the
higher goes first, so the order follows the temporaries' numbers mod 4. In `CCollision::ProcessColModels` (4185c0), the
three brackets of a bracketed `DecompressNormalFloat` (`(i / 4096.0f)`, needed by 415cf0 and 71c2b0) in its one
`GetNormal` call moved the B-spheres `TestSphereBox` copy's temporaries from tv3367/3416 to tv3370/3419 (z first).

**Try:** add or remove float brackets elsewhere in the function until the number lands right (read the last `commute`
line for that source line after each try; `helpers/colhdr/tv.py` prints it). The step isn't one per bracket pair:
bracketing one product of `r*r - y*y - x*x` moved the numbers by 9 or 10, the whole right-hand side by 2, all three
products by 12; one wheel-test bracket by 1, both by 2. Temporaries reached through a dereference are in a different
numbering (blocks of 32, so brackets don't change them mod 4, but a local or a `> 0` test moves them by 1), and another
commute in the same function compares one of those with a plain temporary (rank `(n * 64) & 0xffff`), so a change that
fixes one order can turn another: Android's `i` for the first disk loop's own `k` fixed the z sum but turned the second
disk loop's `[base + index]`. What matched with the bracketed header: all three products bracketed in both wheel-offset
statements plus Android's unbracketed wheel test (`fWheelOffsetCalc - aLineRatios[i] > m_fRadius * WHEEL_LIFT_LIMIT`).
