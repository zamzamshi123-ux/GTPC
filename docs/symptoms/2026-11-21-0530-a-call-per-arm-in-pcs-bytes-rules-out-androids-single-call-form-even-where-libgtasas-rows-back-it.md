# A call per arm in PC's bytes rules out Android's single-call form, even where libGTASA's rows back it

Family: calls

**Symptom:** libGTASA backs Android's form, which picks a value in each arm and makes one call after them, and PC's
function has the call in every arm. `SayJacked` (6497a0) and `SayJacking` (6497f0) in TaskCarAccessories.cpp:
libGTASA has one return, one `Say` call and the DWARF's `Int16 nSpeechVariant` (6239, 6251, no location), and an r15c
splice of Android's text gives libGTASA's code, the location-less local and the return-row epilogue (uar, #3666). PC
has two `Say` calls in SayJacked and four in SayJacking.

**Try:** keep PC's call per arm. lds6 (#3671) measured Android's form under cl: 0x3f bytes for 0x50 and 0x73 for
0xc0 (41 and 81 short), as cl 13 doesn't make one call into several. Ours stays, listed as cl needing it:

```cpp
// PC has a Say call in each branch, where Android picks the context first and has one
bool SayJacked(CPed *pJackee, CVehicle *pVehicle, uint32 StartTimeDelay)
{
    if (pVehicle->m_VehicleAudioEntity.GetVehicleTypeForAudio() == AE_CAR)
        return (pJackee->Say(CONTEXT_GLOBAL_JACKED_CAR, StartTimeDelay, 1.0f, false, false, false) != -1) ? true
                                                                                                           : false;
    return (pJackee->Say(CONTEXT_GLOBAL_JACKED_GENERIC, StartTimeDelay, 1.0f, false, false, false) != -1) ? true
                                                                                                           : false;
}
```

libGTASA's one call doesn't say the source had one: ours spliced under r15c gives the same code too, only with the
epilogue on the brace and no `nSpeechVariant` (clang merges per-arm calls, as with
[11-20-0711](2026-11-20-0711-clang-merges-per-arm-readnone-maths-calls-into-one-on-the-first-arms-line.md)'s maths
calls). It's the rows and the local that back Android's text, and where PC's bytes have a call per arm they outweigh
them: the single-call form is ruled out by the call count alone, before any compile.
