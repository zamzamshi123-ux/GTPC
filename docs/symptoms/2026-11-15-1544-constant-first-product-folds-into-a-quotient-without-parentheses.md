# A constant-first product folds into a quotient only without parentheses

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original multiplies a variable by one folded constant (`fmul 5.0f`, the value of `1.5f / 0.3f`) where
Android's text is a multiply and a divide with the constant first, `(1.5f * fStepDist) / 0.3f`, and that text compiles
to a multiply by 1.5f and a divide by 0.3f.

**Try:** drop the redundant parentheses: cl 13 folds `1.5f * fStepDist / 0.3f` (and `2.0f * fStepDist / 0.3f`) into one
multiply as it does `fStepDist * 1.5f / 0.3f`, but not `(1.5f * fStepDist) / 0.3f`. VC10 gives the Steam re-release's
bytes with or without them. `CPed::SpecialEntityCalcCollisionSteps` (5e3e90) matches this way with Android's text
otherwise, where it had `fStepDist * (1.5f / 0.3f)` (FAKEMATCH #2504).
