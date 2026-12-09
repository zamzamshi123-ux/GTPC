# A kept form that libGTASA's rows or DWARF contradict gets a FAKEMATCH tag, unless PC's original plausibly differs

Family: tools

**Symptom:** libGTASA's rows, columns or DWARF back another form than ours (two early returns where ours has one
test, a local at function scope, one return, another declaration order), cl 13 gives other bytes for it, and ours
stays with a plain "cl needs ours" comment or nothing. Such sites were marked differently pass by pass.

**Try:** re-run the backed form's trial on current main first (whole-file try-func, restored byte for byte). If it
still gives other bytes, tag the site `FAKEMATCH (#3818)` with the evidence and the measured difference, unless PC's
original plausibly differs from Android's text. That needs a reason beyond "cl gives other bytes": mobile edited the
body (an ME note) or PC's code does something else (an RV note). A difference only of order, structure or scope with
the same meaning is debt, so it's tagged. rct (#3820) applied this to ten sites, including:

| function | libGTASA shows | ours | measured |
| --- | --- | --- | --- |
| CTaskComplexEnterCar::GetCameraAvoidVehicle (63a690, TaskCar.cpp:216 (at 6621b8cec)) | two early `return NULL` (1981:5, 1984:5), a switch | one `&&` test into an invented `bAvoid` | 107 bytes from +8 |
| CTaskComplexUseMobilePhone::MakeAbortable (634930, TaskBasic.cpp:2387 (at 6621b8cec)) | `bool rt` at function scope, one return | a return per branch | 241 bytes |
| CStats::GetFatAndMuscleModifier (559af0, Stats.cpp:1962 (at 6621b8cec)) | every epilogue on 3042:2, one `return fModifier;` | FIGHT_SPEED returns | 46 bytes from +10b |
| UpdateVehicleEngineSound / ProcessReverseGear (4f56d0 / 4f8df0, AEVehicleAudioEntity.cpp:1177, 2946 (at 6621b8cec)) | DWARF order pS 3950, Volume 3951 (Frequency 5310, Volume 5311) | Volume first | 12 bytes from +9 / 6 from +1c |
| CPathFind::GeneratePedCreationCoors (44e790, pathfind.cpp:986 (at 6621b8cec)) | `Tries` stepped as a statement (2777:8) in a `while` | a `for` | 2 bytes at +214 |

The two plain notes show the other side. CPedAttractor::DeRegisterPed's `it2` (PedAttractor.cpp:649) is ME: Android's
loop indexes mobile's own array class, where PC walks a std::vector. Interior_c::CalcMatrix (Interior.cpp:213) is RV: PC
passes `m_mat` as both matrices (it pushes it twice, with a 12-byte frame) and has no 64-byte copy into the DWARF's
TempMatrix. aud24 (#3826) re-ran four trials on f0dd218c9, and all still differ. Word the tag for what the rows show and
no more. GetFadingDirection's (Camera.cpp:274 (at 6621b8cec)) first said libGTASA had Android's nested if/else, but the
direction test is on one line (11300:11/:29) with no row for either return, so the rows don't show the inner form. It
now names Android's if/else only as the form tried.

Leave a site unmarked where the evidence doesn't pick a form: a one-character column (CTaskSimpleJetPack's ctor), a row
with one column for either order (CWaterLevel::MarkQuadsAndPolysToBeRendered's `==`, ChooseDJBanterIndex's `== true`),
or names of the same length. Re-read the rows before tagging an old reading too: ld1 read
CEventScriptCommand::GetEventPriority's rows (5787-5793) as `||` continuation lines, but they're separate tests two
lines apart, each with its own return, as ours. For a DWARF local, what PC's bytes rule out decides it
([11-22-1800](2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)).

**Open:** where RV stops and FAKEMATCH starts for older notes is still to be decided. Some earlier passes wrote RV just
because the backed form gave other bytes under cl: the switch-against-if-chain sites, lds's named constants, PedIK's
`fHipYaw` zero. By the rule above those would be tags. The question is on
[#3818](https://github.com/Almamu/gtasa-pc-matching/issues/3818) for the maintainer, and nothing is re-marked until
it's answered. rct's full table, with the sites it left alone and why, is in `~/.cache/gtasa-pc/fm/rct-result.txt`.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
