# Header symbols that can pay for new declarations without a pad

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a change needs header declarations the original has, and they move a count-fragile function in another
unit (here Camera.cpp's 518500/51a740 and Init_overlay.cpp's 5bd830) by a few symbol numbers.

**Try:** measure each candidate with `il-dump.py` (the fragile unit's key symbols, one header swapped at a time), and
find, for each unit, which headers come before its key symbol in include order (PedGroup.cpp's is TaskBasic.h:691, so
a header that comes after it there costs PedGroup nothing). Costs measured on #2544: an in-class inline 3; a body-less
member declaration with one unnamed parameter 2 (VehicleModelInfo.h's SetFlag/ClearFlag); an extern or an enum
constant 1; an alignment-only `_pad` member 1 (CMenuManager's nine: the next member's alignment keeps the layout); and
a derived class's own copy of its base's inline 4 in the units that call it (CVehicleModelInfo::GetClump, which Android
and the DWARF have in CClumpModelInfo only; its out-of-line copy at 4c73a0 kept matching under the base's name). Then
sweep the fragile unit with N forward declarations at its top (`struct p<i>;`, try-func per N) to get its window
(Camera.cpp: main -1..-10, 0 and +2; Init_overlay.cpp: 0 and -2..-48), and pick removals of what the original doesn't
have that land every unit inside its window.
