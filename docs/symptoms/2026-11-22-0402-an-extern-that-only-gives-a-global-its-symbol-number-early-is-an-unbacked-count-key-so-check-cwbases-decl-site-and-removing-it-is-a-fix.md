# An extern that only gives a global its symbol number early is an unbacked count key, so check cwbase's decl site, and removing it is a fix

Family: tools

**Symptom:** moving definitions to the places Android and the DWARF give them breaks a count-fragile function, and the
key it follows is a global of the same file whose definition is far below. #3622 (FAKEMATCH): Camera.cpp's
`gTargetCoordsForLookingBehind`, `TheCamera` and `gIdleCam` at Android's places (its 134/225/316, the DWARF's
169/294/470) put `CCam::Process_DW_HeliChaseCam` (51a740) out of its window. It needed -11 or -13..-16 symbols to
come back. 51a740's keys are gHCM and gHandShaker.

**Try:** read the key's site in crU's cwbase output (keys.json, or the log's `at [file, line] (decl)`) before paying
for a move across it. pay12 (#3786) found gHCM's number came from `extern CHeliCamSettings gHCM[1];` (Camera.cpp:1427,
added in #1278 and right after the class since #2997), not from the definition (now Camera.cpp:7507, the DWARF's
17637). The moved definitions passed over that extern, so it took its number after them. Android declares no extern gHCM, and nothing reads gHCM above its
definition, so the extern only gave the key its number early. A declaration with no backing is a count lever like a
pad, and removing it is a fix, not a payment. With it gone, gHCM takes its number at its definition, below the moved
definitions, and #3622's move cost no key. Camera's joint room went from -9..+3 to -6..+6, and the tag was closed.
pay12 dropped the Android-absent `extern CIdleCam gIdleCam;` too (0, same bytes), since the definition now comes ahead
of every use. The externs #3774's emission order left ahead of Camera.cpp's data blocks aren't keys and are needed,
because functions defined above their data read them. So check each one with cwbase, and don't remove them all.
[11-20-1814](2026-11-20-1814-an-extern-then-a-later-definition-orders-bss-by-the-definition-and-a-constructed-one-costs-numbers.md)'s
keep-the-extern advice holds where a use above the definition needs the extern. Where only the count did, it was a
lever.

**What a redundant declaration costs (ext, #3802).** ext removed the local externs and prototypes Android's same file
lacks where a header the unit reads declares the name or the unit defines it before any use: 33 in Camera.cpp (left
over from #3774's reorder), PedGroup.cpp's two, train.cpp's `mod_Buoyancy`, Init_overlay.cpp's `RsRwInitialize` and
about 16 in units with no fragile function, all with the same bytes. Two costs came out of it:

- **a function redeclared in a .cpp costs again, 1 plus 1 per parameter, though a header declared it first.**
  Init_overlay.cpp's `int RsRwInitialize(void *param);` (skeleton.h:188 declares it) was 2 symbols: its removal moved
  5bd830's map by exactly 2 on e0e176ca8 (room -31..+3 to -31..+5), so the count is per declaration, not per name, as
  [11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md) has it;
- **a variable's extern ahead of its definition gives the variable its number there.** With Camera.cpp's 33 removed,
  each takes its number at its definition, and as all 33 definitions are still ahead of Camera's keys, the four maps
  didn't move (518500 -31..+21, 51a740 -3..+9, 51b120 -13..+29, 51b850 -8..+28). Only `pStoredCopPed` (Camera.cpp:897 before #3802, :885 after),
  a 518500 key, moved, by -6, inside its window.

cwpredict models an extern's removal as -1 at its line and said UNKNOWN for Camera, so confirm a batch of removals
with cwprobe, as ext did. Keep externs a function above the definition reads, those Android's same file has, and the
`extern const` + definition pairs that give a namespace-scope const external linkage.
