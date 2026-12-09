# Class-template members wait by the same rule, so a pool's flag accessors below New and Delete held every pooled operator new and delete

Family: order

**Symptom:** a class's `operator new` or `operator delete`, which only calls its pool's `New` or `Delete`, comes out
with the functions held to the end of the unit, where the original has it in place. ord6's census
([11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md))
set CPool's members aside as "a template, compiled at the end anyway", and ord7's Events.cpp passes
([11-24-1400](2026-11-24-1400-the-original-defined-its-files-in-androids-order-and-its-held-functions-come-out-in-passes-over-that-order.md))
explain `CEvent::operator new` and `delete` the same way.

**Try:** treat a class template's inline members like any others. A member of a template whose in-class body calls
another member whose body comes further down the class waits, and so does every function that uses it. Ours had
`CPool`'s `New`, `Delete` and `Init` in the class above `SetIsFree` and `SetReference`, which they call. libGTASA's
DWARF has the four flag accessors in the class at Pool.h:80, 81, 93 and 97, and `New`, `Delete` and the rest defined
after the class (197-424), so in the original nothing in Pool.h calls a body that comes later.

ordw (#4110, #3750) moved the four accessors to the top of the class (Pool.h:19-37), ahead of every inline that calls
them. That moves no symbol, so it costs 0 in every unit. Alone, on 2305afcfe, it took `link7.py --compare` from 281 to
277 of 11810: Ped.cpp, Object.cpp, Vehicle.cpp and PedIntelligence.cpp each had one fewer function out of place, their
pooled classes' `operator new` or `delete`. Events.cpp's count didn't change with it, so the template rule doesn't
explain CEvent's `operator new` and `delete` in the original's second held pass. What holds those there is still open.

Defining `New`, `Delete` and the rest after the class, as the DWARF has them, would give the same waits but cost a
declaration and a definition per function in every reader of Pool.h. #4110 left that layout to the maintainer as a
judgment call, and the table of all such header moves is in [2353 (DWARF
table)](2026-11-24-2353-libgtasas-dwarf-definition-lines-for-every-header-inline-find-the-headers-where-a-caller-waits-in-one-build-and-not-the-other.md).
