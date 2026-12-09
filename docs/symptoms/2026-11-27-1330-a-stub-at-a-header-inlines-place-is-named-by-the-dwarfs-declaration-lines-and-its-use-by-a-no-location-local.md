# A stub at a header inline's place is named by the DWARF's declaration lines, and its use by a no-location local

Family: tools

**Symptom:** an unreferenced 16-byte own function sits among a unit's header-inline copies in the original, at a
header's place ([11-27-1141](2026-11-27-1141-an-own-stub-among-the-originals-inline-copies-is-a-header-inline-copy-not-a-precompiled-merge.md)).
Android's header declares nothing with a matching body there, and our sources have no call that could emit it.

**Try:**
- **List what libGTASA's DWARF declares at the place, with lines.** Every member's `DW_AT_decl_line` is the original
  header's line. The gap to the next declaration is the length of an in-class body: in PedIntelligence.h a
  one-statement body takes five lines (`FlushDecision` 1042-1046) and `~CDecisionMaker() {}` two (1024-1025). So
  `ClearDecisions` at 1032-1035 is a declaration, `{`, `}` and a blank: an empty body, `ret` on PC.
  - Keep only the declarations libGTASA has no code for (no symbol): inlines, or functions nothing defined.
  - Match the stub's bytes to the signature: `ret` is a void member with no parameters, a destructor or a cdecl void;
    `ret 4` a member with one; `mov eax, ecx; ret` an empty constructor; `xor eax, eax; ret` an int returning 0.
  - A neighbour taken from an earlier object isn't in this object's run, so look across the whole gap between the
    copies on either side, and drop a candidate whose copy the exe already has elsewhere (one name, one copy).
- **Look for the use in the DWARF's locals with no location.** A local the DWARF keeps with no location, in a function
  that has no code for it, is a value that was computed and dropped. If an empty inline's result was all it held, its
  call compiled out on both platforms and left only the copy on PC:
  - CTheScripts::Process keeps `UInt32 Timer` (script.cpp:3823) with no location, and Timer.h:96 declares
    `uint32 CTimer::GetDebugTimer()`, which nothing has code for. script.obj's `xor eax, eax; ret` (4633d0) sits right
    after Timer.h's GetTimeElapsedInMillisecondsNonClipped (87).
  - CVehicleThreatScanner::ScanForVehicleThreatEvents (PedIntelligence.cpp:2324-2356) has no code on Android or PC
    (`ret 14h`) and keeps `vPedPos` and `int i` with no location. Its only CVehicleThreats parameter is the one class
    whose `IsThreat(const CVehicle &) const` (PedIntelligence.h:693) is PedIntelligence.obj's `xor al, al; ret 4`.
  - A body the DWARF has no local for gives no use, and a use found this way is still a reconstruction of the
    statement: it needs the maintainer's ruling before it lands (an invented call is a FAKEMATCH).
- **A body costs counts even with no new declaration.** Turning `IsThreat` and `ClearDecisions` from declarations
  into in-class bodies (stb, scratch) placed PedIntelligence.obj's 102 copies, but PedGroup.cpp's 5f8180
  (window -4..+1) differed by 9 bytes: the bodies move every PedIntelligence.h reader's symbols. Price the payment with
  `count-windows.py` before asking for the ruling.
- **Check a candidate with one unit's compile** before a full build: give it the body and a use in a scratch copy, and
  `unitorder.py` (pchc's kit) prints the unit's `.text` against the original's, with `ALIAS=` mapping the inline's
  name to the stub's address.

Tools (backed up to ~/.cache/gtasa-maintainer/stb/): `dwindex.py` indexes every header subprogram declaration in the
DWARF dump with its line and linkage name, `hw.py FILE LO HI` lists a header's window marking those libGTASA has code
for, `objtext.py OBJ` prints a raw object's `.text` order with the reference map's addresses (deduped copies too).
