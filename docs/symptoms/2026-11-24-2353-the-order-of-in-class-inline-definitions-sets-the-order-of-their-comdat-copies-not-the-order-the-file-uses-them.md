# The order of in-class inline definitions sets the order of their COMDAT copies, not the order the file uses them

Family: calls

**Symptom:** two out-of-line copies of a header's inlines that one unit emits come out swapped against the original
in LINK 7's layout. `link7.py --compare` lists them among the places where LINK's address minus the original's
changes, though the code is the same.

**Try:** put their definitions in the header in the order of the original's copies. The copies follow the order of
the definitions, not the order in which the file first uses them. Frontend.cpp emits CPad's mouse-wheel getters. It
tests `GetMsWheelForward()` first (Frontend.cpp:2597, 2604) and `GetMsWheelBackward()` later (2655, 2662), but the
original's copies are Backward at 572e50 (`mov al, [b7341c]`, `m_bWheelMovedDown`) and then Forward at 572e60
(`mov al, [b7341b]`, `m_bWheelMovedUp`). Android's Pad.h declares them in that order (its lines 362-363, from
the commit that created Android's header, not a PC-forms wave). nit1 (#4111) swapped our two in-class definitions to
Backward then Forward (Pad.h:494-495), and LINK's copies came out in the original's order. The bytes are the same, and
the address-delta places went from 2467 to 2466.

So when two copies from one unit are swapped, look at the order of their bodies in the header first. Android's
header, or libGTASA's DWARF declaration lines, can give the order to use. The copies' place in the unit's run is the
calls table's rule (used inlines are emitted before the file that uses them, [decompiling.md](../decompiling.md#calls-and-inlining-calls)).
