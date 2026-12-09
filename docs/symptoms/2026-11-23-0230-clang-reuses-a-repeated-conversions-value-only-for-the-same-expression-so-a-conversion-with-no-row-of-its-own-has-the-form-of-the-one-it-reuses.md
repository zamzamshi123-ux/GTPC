# clang reuses a repeated conversion's value only for the same expression, so a conversion with no row of its own has the form of the one it reuses

Family: order

**Symptom:** a statement in libGTASA has no row for an operation it must contain, such as the second `DEGTORAD` of a
heading converted twice, so its column can't tell you which spelling it had. Its code is a register that an earlier
statement computed.

**Try:** take the form from the earlier statement. clang (GVN) reuses a value only when the two expressions are the
same. Float operations aren't reassociated without fast-math, so `x * PI / 180.0f` (`(x * PI) / 180.0f`) and `x * (PI /
180.0f)` are different values, and one can't stand in for the other. deg (#3869) used this in
`CRunningScript::ProcessCommands800To899` (481300). The `vmul` (34810c) and `vdiv` (348118) of
`temp_mat.SetRotateZ(DEGTORAD(fHeading))` are both at row 1398:26, the macro's one column, and the quotient stays in
`s20`. The later `pObj->SetHeading(...)` has no multiply or divide of its own, so it reuses that value. Its conversion
was the same expression, and the pre-folded `fHeading * (PI / 180.0f)` that ours had is ruled out. deg wrote it
`pObj->SetHeading(DEGTORAD(fHeading));` (script4.cpp:600, below SetRotateZ's at :566), with the same bytes. The rows
don't separate the macro from the written-out `fHeading * PI / 180.0f`, as both are the same expression. deg took the
file's own macro.

It holds for any repeated float expression. A missing row where Android's text has a second copy says that the copy did
the same operations in the same order as the first. Brackets that don't change the order, such as the macro's `(x)`,
make no difference.
