# A local the DWARF lacks can be a compound assignment on a variable it has, or a member read back

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: locals

**Symptom:** a float result only matches through a named local that libGTASA's DWARF doesn't list (#2396's shape:
the value stays on the x87 stack for the next use, `fstp st(0)` after a `pop`), and Android's text, the expression
passed straight in or converted in place, is many bytes off.

**Try:** read the `shift` hunk `tools/line-diff.py` gives the local's line: its "N characters before the code" is the
length of what the original had ahead of the operator in place of `float fLocal = `. In `CTrailer::ProcessAI`
(6cf590) the subtraction is at 324:17 where `float fSteer = fHeadingDiff - fThisHeading;` puts it 15 characters
later, and `SetSteerAngle` is inlined at 325: column 17 is the `-=` of `\t\t\tfHeadingDiff -= fThisHeading;`, and
`fHeadingDiff -= fThisHeading; SetSteerAngle(fHeadingDiff);` matches with no local. In
`CGameLogic::RestorePlayerStuffDuringResurrection` (442060) the original's 1150 has the store at 32 and both the
multiply and the divide at 34 (one column: a macro, 2026-11-14-0248) and 1151 only a store: that's
`pPlayerPed->m_fCurrentHeading = DEGTORAD(NewHeading);` then `pPlayerPed->m_fDesiredHeading =
pPlayerPed->m_fCurrentHeading;`, with `DEGTORAD(x)` as `((x) * PI / 180.0f)` (cl folds `x * PI / 180.0f` into one
`fmul` by 0.0174533, as the original's code has) and SetHeading given `DEGTORAD(NewHeading)` again. That matches
without `Heading`; three `DEGTORAD(NewHeading)`s are 225 bytes off (`fst`, `fst`, `fstp`, where the member read back
gives the original's `fld st(0)`). Where the original's row is Android's own statement (`m_fAngle += m_fAngVel;` at
CDoor::Process's 163, the `+=` and the load at Android's columns), the local stays: cl stores the member with `fstp`
and reloads it, 204 bytes off.
