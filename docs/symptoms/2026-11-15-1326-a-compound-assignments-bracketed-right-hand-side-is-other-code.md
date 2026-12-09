# A compound assignment's bracketed right-hand side is other code

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: floats

**Symptom:** a statement that libGTASA's rows and Android write as `x *= a / b;` (the operator's column right after `x`)
is 183 bytes off on PC (11 bytes shorter, with the constant read from another place), while our
`x = x * (a / b);` matches. Seen in `CAutomobile::DoBurstAndSoftGroundRatios` (6a47f0), on the railtrack bump angle,
where `b` is a `static const float`.

**Try:** keep the compound operator and bracket its right-hand side, `x *= (a / b);`: it matches 6a47f0 and leaves the
unit's other functions matching. It's #1706's redundant bracket (a bracket round arithmetic is natural code), and it
puts `*=` at the column the rows have. `x = x * (a / b)` and `x *= (a / b)` give the same code; `x *= a / b` doesn't.
