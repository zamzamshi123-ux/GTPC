# A switch's compare chain takes the switch statement's column, an if-chain the condition's

Family: flow

**Symptom:** libGTASA compares one value against several constants, and Android's text has an if/else-if chain where
the compares sit at a bare statement column (the `if`'s keyword column), not inside the condition.

**Try:** write a `switch`. Under r15c a switch's compare chain gets the switch statement's column, and an if-chain gets
the condition's column (`\tif (` puts it at 6), as
[11-14-0403](2026-11-14-0403-a-select-whose-row-is-at-a-keyword-column-is-a-switch.md) found for a single select.
`CVehicle::ProcessWheelRotation` (6d1230, epi4 #3576, a lead on #3403): the first compare is at 1383:2 (the second shares
the return's row),
every return is on one row (1398:2), and the DWARF has `WheelPitchIncrement` (1381, with a location). An r15c splice of
this gives libGTASA's rows:

```cpp
float WheelPitchIncrement;

switch (WheelState)
{
case WS_SPINNING:
    WheelPitchIncrement = -1.1f;
    break;
case WS_LOCKED:
    WheelPitchIncrement = 0.0f;
    break;
default:
    WheelPitchIncrement = -DotProduct(WheelSpeed, vecForward) / fRadius;
    break;
}

return WheelPitchIncrement;
```

Android's if-chain puts the compares on the condition's column, and explicit `WS_ROLLING`/`WS_SKIDDING` cases with no
`default` change the code. Ours is already a switch, but it returns from the cases where libGTASA has the located local
and one return row. afx (#3582) measured this form: cl gives the same bytes, and it landed. The default arm's statement
is at depth 3 on 1394 (`-` 26, `/` 62), two lines later than this layout puts it, so the original's blank lines or
extra labels aren't known (aud6). Under cl 13 a long sparse switch can still need
an if-chain to get PC's compare order
([11-16-0428](2026-11-16-0428-a-compare-chain-in-case-order-is-an-if-else-chain-where-android-has-a-switch.md)), so
measure before landing.
