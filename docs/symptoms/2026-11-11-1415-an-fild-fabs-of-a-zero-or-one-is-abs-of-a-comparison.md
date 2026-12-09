# An `fild` / `fabs` of a 0 or 1 is `Abs` of a comparison

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: game

**Symptom:** where a test should be `fabs(a - b) > c`, the original computes the comparison first, as an integer, then
takes the absolute value of that and tests it against zero:

```
fld [a]; mov [esp+1Ch], 1; fsub [b]; fcomp [c]; fnstsw ax; test ah, 41h; je L; mov [esp+1Ch], 0
L: fild [esp+1Ch]; fabs; fcomp [fZero]; fnstsw ax; test ah, 44h; jnp skip
```

Seen in `CTaskComplexGoPickUpEntity::ControlSubTask` (691d50, #266), where Android has
`CMaths::Abs(fInputDirn - fTargetHeading) > PI / 4.0f`.

**Try:** the bracket after the comparison, `CMaths::Abs(fInputDirn - fTargetHeading > PI / 4.0f)`. The `bool` is
converted to a float for `Abs(float)`, which is the `fild`, and the `if` tests it with `!= 0`. The function matched with
that and nothing else changed. It's a bug in PC's source, not a workaround, so it isn't a FAKEMATCH; the code says so in a
comment.
