# A shared return reached by several webs is split per edge, which keeps a short constant 32-bit

Family: locals

**Symptom:** a function returning a short (`OSErr`) has `mov eax, 0FFFFF827h` for one error path, where `return
invalidTrack;` gives `mov ax, 0F827h` (a returned constant, #2568), and another path leaves through a 16-bit `mov ax,
si`, while the early failures' results stay in eax and a callee-saved register is still saved only after them (4e7990
`GetMovieMedia`). Every form with a separate result variable either puts the save at the entry (the nested `if (err ==
noErr)` blocks, 66 bytes) or makes the last copy a 32-bit `mov eax, esi` (11 bytes).

**Try:** send every error through one `bail: return err;` (`if (err != noErr) goto bail;` after each call, and `err =
invalidTrack; goto bail;`), with ONE variable. In the logging C2 the return comes out split per incoming edge before
colouring (new blocks L615xx at the return's line in "order regs"): err gets one web per def (FSpGetFInfo's and
OpenMovieFile's in eax, NewMovieFromFile's and invalidMedia in esi, invalidTrack alone in eax). invalidTrack is still a
variable's def, so the demanded-bits pass widens it to `mov eax, imm32`, and the esi web's own return is the 16-bit
`mov ax, si`. The split copy for the last path is laid out right before the exit and is a restore point, so the
shrink-wrap condition (#2597, f2598) holds. With only some failures on `bail` the split doesn't happen and the copy is
32-bit, or the extra edge blocks sit between the last restore point and the exit and esi's save climbs to the entry.
4e7990 matches this way (FAKEMATCH #2827: PC-only, nothing backs the gotos); VC10 compiles the same text to Steam's
copy byte for byte.
