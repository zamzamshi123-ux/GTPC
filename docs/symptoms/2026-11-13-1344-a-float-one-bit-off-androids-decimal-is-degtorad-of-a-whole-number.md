# A float constant one bit off Android's decimal is `DEGTORAD` of a whole number of degrees

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** a function's code matches and `try-func.py` still says it differs, with `data at 863228 differs:
683b5440 against 673b5440`: a literal copied from Android's source (`3.3161259f`, `0.48869222f`) is the float next to
the original's. `CCamera::TryToStartNewCamMode` (51e560), the heli cameras' angles.

**Try:** the original's values are `DEGTORAD(190.0f)` and `DEGTORAD(28.0f)` (`x * PI / 180.0f`, which cl folds to
0x40543b67 and 0x3efa35dd), where the decimals in Android's source round to ...68 and ...de. 60 and 145 degrees give
the same bits both ways. Write the macro for all four: the angle in degrees is what the source had.
