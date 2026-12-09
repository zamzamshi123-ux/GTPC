# Header inlines compare through a VFS overlay of Android's header, and a body-scoped `char` macro keeps 8-bit text's columns

Family: tools

**Symptom:** the line-diff and DWARF sweeps skip a function defined inside a class body in our header (libGTASA keeps a
weak out-of-line copy of it), because a body splice into a `.cpp` can't hold an in-class definition. Or they skip our
8-bit text bodies (font.cpp, messages.cpp), which don't compile in Android's 16-bit files.

**Try:** (p3d, #3574, `fm/p3d/README.txt`)

- **Header inlines:** splice our in-class definition into a copy of Android's header, in place of Android's, and
  compile Android's own `.cpp` for that header (same stem, else the twin of our row's file) with `-ivfsoverlay`
  mapping Android's real header path to the copy. `#pragma once`, the header's includes and the file name on the rows
  all stay Android's. `__attribute__((used))` on a line of its own before the definition, with `#line` restoring the
  numbering, makes clang emit the copy. No prelude is needed, since the text sits in a class body. 1028 of the 1237
  header inlines with a libGTASA counterpart now compare (`kit/hdr.py`, `hsweep.py`, `hcsweep.py`).
- **8-bit text bodies:** a `#define char GxtChar` scoped to the body (a keyword macro, which the postlude `#undef`s)
  keeps every token at its column, unlike dwt3's sed-ed copies
  ([11-20-0306](2026-11-20-0306-pcs-8-bit-text-and-rwrgba-brace-inits-compile-in-androids-files-through-templates-a-body-only-struct-and-a-sed-ed-symlink-tree.md)).
  A `typedef char PC_char` covers the few bytes Android keeps as `char`, and dispatch macros add the arguments mobile
  added (`GetHeight(false)`: lossy, a `mov` on the call row). 33 of 33 compare. `kit/rewrite4.txt` is keyed on line
  numbers, so re-check it after font.cpp moves.

Together with the C1/D1 retry
([the alias file](2026-11-20-1050-clangs-dwarf-names-only-the-c2-d2-constructor-so-a-c1-d1-lookup-finds-no-subprogram.md)),
this took the sweeps from 9062 to 10123 of 17042 matched functions compared, and none of the 3946 earlier DWARF results
changed. Of the 761 functions that have a counterpart and still don't compare, 160 are PC's platform layer, 98 are
PC-only members of mobile-rewritten classes, 200 are other compile errors and 175 are implicit on one side. The
first header-inline results landed with the same bytes: Events.h's inlined `GetInflictor` placements and the DWARF's
local names in `CEventEditableResponse::Clone` (`p`) and `CTaskComplexBeCop::Clone` (`pClone`).
