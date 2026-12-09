# cl folds a float chain of constants into one only when the variable comes first

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** a function matches only with a constant sub-expression bracketed, `x * (k1 * k2 / k3)` or
`x * (k1 / k2)`, so the asm has one `fmul` by the folded constant, while the original's columns show one row per
operator, a chain written out.

**Try:** the chain with the variable first. cl 13 at /O2 folds `x * k1 * k2 / k3` (left to right, so the variable is
in the innermost product) into `x * (k1 * k2 / k3)`, and `x / k` into a multiply by its reciprocal, but not a chain with
a constant first, `(k1 * x) / k2`:
- `CBoat::ProcessControl` (6f1770): `m_fMass * 0.008f * 100.0f / 125.0f` and `m_fMass * -0.001f * 0.008f`, Android's
  text, which libGTASA's columns at boat.cpp:828 show, match as well as the bracketed
  `m_fMass * (0.008f * 100.0f / 125.0f)` they replaced.
- `CPed::SpecialEntityCalcCollisionSteps` (5e3e90): `fStepDist * 1.5f / 0.3f`, `fStepDist * 2.0f / 0.3f` and
  `fStepDist / 0.3f` match like `fStepDist * (1.5f / 0.3f)` (one `fmul` by 5.0f), but Android's
  `(1.5f * fStepDist) / 0.3f`, whose columns are the original's (Ped.cpp:8139, 42 and 53), multiplies by 1.5f and then
  divides (54 bytes). So there the original's order doesn't fold, and the match is still a workaround (#2504).
