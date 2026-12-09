# VC6: a value stored once after a switch keeps every case in one register, and its type groups the ORs

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 whose switch stores a packed pixel through a pointer in each case
(`*pixel = ...; break;`) has every case's registers swapped against the original (ecx for its edx), one case's ORs
flattened where the original keeps two groups and needs a fourth register (so it saves esi on entry, the draft only
in the one case that needs it), and a case that calls and then stores laid out in line where the original has its
store at the very end of the function. `_rwD3D9RGBToPixel` (7fee20), 111 instructions of 179.

**Try:** work the value out in a local in every case and store it once after the switch
(`RwInt32 pixel; switch (...) { case ...: pixel = ...; break; } *((RwInt32 *)pixelOut) = pixel; return TRUE;`).
VC6 copies the store and return into each case, so the code looks as if each case stored for itself, but the value is
one live range: the case whose result a `mul` leaves in edx gives edx to all of them. The local being signed keeps
the 4444 case's `int` ORs in VC6's own grouping (alpha with red, green with blue), where a store through
`RwUInt32 *` flattens them (through `RwInt32 *` they group too; with an unsigned local the function was further off,
not looked into); casts and brackets in the expression change nothing. The case that calls
takes the result straight into the local (`&pixel`), and what's left of it is the function's own tail. Last, of two
cases with the same tail (555 and 1555) VC6 keeps the copy of the one written second and the first jumps into it,
whatever order they're laid out in, so 555 is written ahead of 1555. 7fee20 matched.
