# A libGTASA inlined call our text lacks can be a statement mobile added, so check PC's bytes before calling it a payment

Family: game

**Symptom:** counting libGTASA's `DW_TAG_inlined_subroutine` records per callee against our text, to find an original
statement a draft dropped (a pad's backed replacement, a count payment), turns up a record with no call in ours.
pad (2026-11-22) did this for the 15 pad tags. In `CRunningScript::ProcessCommands1200To1299` (48b590, #2351) the DWARF
has a `GetPosition` inlined at script7.cpp's line 2065, in COMMAND_CREATE_SWAT_ROPE, where ours has no call.

**Try:** find the statement in Android's text and check PC's code for it before treating it as missing. Android's case
has `TempCoors = pPed->GetPosition();` ahead of `ClearSpaceForMissionEntity(TempCoors, pPed)` (Android
script7.cpp:646), and our case passes `TempCoors` without setting it (script7.cpp:652), and 48b590 matches the exe
that way (its pad is elsewhere), so PC's code has no such load. The line is mobile's, perhaps a fix, and no evidence
for PC. In the other pad functions
the per-callee differences were clang's inlining and CSE choices, not statements. A record our text lacks is a lead
only once PC's bytes have the call or its inlined code at that place.
