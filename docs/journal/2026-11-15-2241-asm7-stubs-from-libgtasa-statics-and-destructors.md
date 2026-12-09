# 2026-11-15: still-asm stubs from libGTASA's statics, static members and destructors (asm7)

**Done:** 720f90 is `??0CLightFx@@QAE@XZ`, CLightFx's implicit constructor (its four CVectors' empty constructors, so
`mov eax, ecx; ret`). libGTASA's specialfx.cpp defines `CLightFx CLightFxs::m_aLightFxArray[32]` right after
`CCheckpoints::NumActiveCPts`. PC has none of CLightFxs' functions, but its .bss still holds the array: the 0xa00
bytes (32 * 80) at c7f858-c80258, between m_aCheckPtArray (32 * 56 from c7f158) and ms_user3dMarkers, which no code
reads (the only immediates in the gap are CCheckpoints' loop ends). The copy sits where that definition puts it, between
CCheckpoint's and user3dMarkers' constructors. CLightFx and CLightFxs are declared in specialfx.cpp, with only the data
members, as nothing else on PC uses them. As 2026-11-15-2201 says, the file's guard `?$S32@...AddWeaponStreak` became
`?$S34`, so it has an alias row too.

**Left, with what was checked:**

- 4abc90 is `~CPedDamageResponse` and 6d0a00 is most likely `~CAutoPilot`. Both compare as matching from libGTASA's
  user-declared destructors (symptom 2026-11-15-2241), but the header change flips functions with no pad elsewhere
  (5f8180 and the Camera.cpp pair), even as a bare declaration. Backed out, and noted on #36 and #22.
- The class-typed variables of every stub unit's CU: file statics, function statics, locals (`vars.py`) and static
  member definitions (`DW_TAG_variable` with `DW_AT_specification`, `vars2.py`). Their default constructors and
  destructors are all placed already, or Android-only (RwRGBA's). The only static member PC doesn't define is
  m_aLightFxArray. The CPad mouse states and CAutomobile::vecHunterGunPos are defined in other files.
- Pad.cpp's four, Matrix.cpp's 59b890, StencilShadows.cpp's 70f990, hud.cpp's 589260 and 58aa40 and Radar.cpp's
  585fe0 sit among their files' own functions, not in the copy runs, so a variable can't emit them.
- 572d90 (`ret` before CMousePointerStateHelper's SetUpAndDownInverted): the DWARF's `Init` (Pad.h:72) fits the order,
  but Android gives it no body and nothing calls it, so there's no evidence for its body.
- The `ret N` and constant stubs in copy runs (Camera's nullsubs, 5f0050, 4d38d0, 55f450, 4b8760): no variable of
  theirs emits them, an empty inline leaves no inlined-call DIE in libGTASA, and asm1's scans found no fitting
  getter.

**How:** scratchpad/asm7/vars.py and vars2.py dump the variables and static members; cands2.py, missdtor.py and
sdefs.py cross them with config/matched and our objects.
