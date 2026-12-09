# A library member whose code is only static data has no line in LINK's map, and looks unpulled

Family: tools

**Symptom:** `link7.py --compare` says LINK pulls 1 of DINPUT8's 2 members' code, 0 in the original's order. The
original has dinput8.lib's `dilib5.obj` (817530) and `dilib4.obj` (8175e0) in its code, and the one LINK "pulled" is
`DINPUT8.dll`, the import member whose thunk LINK writes. Both dilib members were pulled, in that order: their .text
is nothing but the static tables `c_rgodfDIMouse2` and `c_rgodfDIJoy2` (DIOBJECTDATAFORMAT arrays), which the public
`c_dfDIMouse2` and `c_dfDIJoystick2` in their .rdata point at (`rgodf`, +0x14: 817a00 and 817ab0 in LINK's image), and
LINK's map lists only public names and static functions, so neither member has a line in its code.

**Try:** find such a member by its section's bytes in LINK's .text, its relocations masked (link7.py's
`unnamed_code`), and leave the import members (`*.dll`) out of the members' code, as their thunks are LINK's own
import tables. DINPUT8 is 2 of 2 in order. Before reading a member as missing, check whether its code section has a
public name at all (`llvm-objdump -t`: a `scl 3` symbol only).
