# Compare the inline lists of PC's own text and libGTASA: an inline only libGTASA has, on a line with rowless neighbours, is an operator the original used

Family: calls

**Symptom:** PC's text writes a vector update member by member, as Android's does (`vecSpeedDampForce.x *=
fSpeedDampingScale;` and the same for y and z). colfit's column diff of the lines round it shows nothing wrong, because
libGTASA has no rows there to compare. `CVehicle::FlyingControl` (6d85f0, #2881) had three such member statements.

**Try:** splice PC's own function text into colfit, not Android's, and diff the inline lists (its `lib only inl` and
`cand only inl` lines). In FlyingControl, libGTASA's DWARF inlines `CVector::operator*=(float)` (`_ZN7CVectormLEf`) at
call line 4162. Its three multiplies are the only code on that line, and 4160 and 4161 have no rows (all libGTASA's
Vehicle.cpp). Three member statements would each have a row, so the original wrote one compound assignment,
`vecSpeedDampForce *= fSpeedDampingScale;`. mem landed it in #4166 (main's Vehicle.cpp:2862). Most other `only inl`
entries are line-split artefacts: the same inline, on a statement split over lines another way. mem's kit is in
`~/.cache/gtasa-pc/fm/mem/`: `cf.py` runs one colfit variant, `gen.py` runs many one-line candidates for one line, and
`pcfix.sh` turns PC text into something Android's file compiles.

The compound operator isn't neutral under cl 13. Going through the inline instead of three member statements shifts cl
13's late split numbers the same way an early-temporary pad does, without changing code. In FlyingControl that is worth
one dead product. #2881's invented dead statement (main's Vehicle.cpp:2890) went from 9 products to 8, the tag stays,
and these are the counts now:

| Products in the dead statement | Result |
|---|---|
| none | 24 bytes from +163 |
| 1 | 24 bytes from +163 |
| 3 to 7 | 6 bytes at +1427 (the autogyro's `DotProduct(vecAirSpeed, vecRotorUp)` order) |
| 8 to 12 | matches |
| 16 or more | 18 bytes from +163 |

Commuting operands to libGTASA's column order (a constant first, sum terms swapped) was numbering-neutral there.

The same comparison found nothing new for these:

- **#2739, CRope::Update.** Its only difference is libGTASA's inlined DotProduct at its 692, where PC writes the
  product out, and that is no better than the written-out form under cl 13. colfit does show that CRope's 705 and 707
  are copy-initialised (`CMatrix OriginalMatrix = pWeightPhys->GetMatrix();` fits column 32), which hasn't been tried
  under cl 13.
- **#2101, #2735 and #2104.** CTrain::DoTrainGenerationAndRemoval, CShadows::CastShadowEntityXY and
  CCarCtrl::PickNextNodeToFollowPath have no inline or member-read difference.

This extends #4160's rule that an overload in libGTASA's inline list shows the call's argument form
([11-25-2256](2026-11-25-2256-a-matrixs-translation-read-through-its-members-numbers-them-where-gettranslate-doesnt-and-the-columns-tell-the-two-apart.md)
is the member-against-accessor side). Here the inline is the whole statement: an operator the original used where PC
writes the members out.
