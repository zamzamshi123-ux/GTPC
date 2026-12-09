# r15c puts an inlined call's call_line where the call starts, and a merged `ldrd` on the second argument's line

Family: tools

**Symptom:** libGTASA has an argument's load on the line BEFORE the line of the inlined call that takes it, and it
looks like the call was only laid out over two lines (the arguments on one line, the call on the next).

**Try:** don't read it as a re-laid call. Under r15c an inlined call's `DW_AT_call_line` is the line where the call
starts, whatever the layout, and when clang merges two member loads into one `ldrd` the row takes the second
argument's line and column. So no layout of the same call puts an argument load on the line before its call line;
something else was written there. `CPedIK::PointGunInDirection` (5fdc00; lds2 #3598, #3489's site): libGTASA has the
merged at.x/at.y `ldrd` on 301:87 and the inlined ATan2's call_line on 302. Every layout of Android's
`fHipYaw = CMaths::ATan2(-pMatrix->at.y, -pMatrix->at.x);` lds2 spliced put the call_line on the call's first line
and the `ldrd` on at.x's line: one line gave relative column 58, the arguments split over two lines 42, and `ATan2(`
with its arguments on the next line 38. Layout can't change cl's code either: with the two-line layout cl still loads
at.x first (0x1b7 bytes against 0x1b0, 157 differ from +f1), so the FAKEMATCH tag there stays. The line-number half of
this sits with [11-20-0710](2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md):
a declaration two lines above an initialiser's inlined call line (`CVector::Normalise`'s `MagSqr`, 63 against 65, lds2)
is `T v;` then `v = call();`, and a declaration on the call's own line (`NormaliseAndMag`'s `rsqr`, 91) is
`T v = call();`.
