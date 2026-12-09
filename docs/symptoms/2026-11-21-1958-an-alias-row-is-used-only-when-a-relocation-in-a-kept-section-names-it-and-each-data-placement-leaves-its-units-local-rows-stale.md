# An alias row is used only when a relocation in a kept section names it, and each data placement leaves its unit's `__local_` rows stale

Family: tools

**Symptom:** `config/aliases/<unit>.csv` has rows for names that look gone from the source (a static that moved, an
invented constant that became a literal), or a unit's data was just placed (#2746) and you want to know which of its
rows still do anything. Matching names against the source misses some and wrongly flags others: lit's name match
found 29 "unused" `.rdata` rows (#3722), and the relocation check below found 1036.

**Try:** decide it the way `build.py` does (als, #3733). `ready_object` (tools/build.py:899-919) makes a name
external, so that a row can send it to a label, in two cases: a static whose home section isn't placed, as
`__local_<stem>_<name>`, and a symbol of an unplaced section that some unit aliases or a placed section uses. The
script then writes one global `"name" = label;` per uncontested name (build.py:1054-1057). So a row is used only when
a relocation in a KEPT section of some link input names it after `ready_object` (everything but `.unused`,
`.debug$S`, `.debug$F` and `.drectve`). Run `llvm-objdump -r` and `llvm-nm` over every object in the response files of
the matching, patched and `--nonmatching` links (ready objects, asm, libraries, thunks), and remove a row only when
none of them names it or defines it and no row uses it as a label (`~/.cache/gtasa-pc/fm/als/bin/stale.py`,
`refs.py`). That removed 4776 rows from 368 files with the same bytes: every section of the `--nonmatching` exe the
same, only its COFF symbol table shorter.

Most of them (4688) were `__local_` statics. When #2746 places a unit's data in its own `.dXXXXXX` sections, the
statics there stay the object's own and nothing goes through their rows any more. #3727 left 78 such rows
(Bike, Ped, handlingMgr, replay) and #3734 left 67 in Automobile (removed in #3743). So re-run `stale.py` after every
data-placement merge. Rows that look unused but have to stay are
[11-21-1958](2026-11-21-1958-alias-rows-that-must-stay-though-their-unit-doesnt-use-them-contested-names-a-librarys-string-and-constants-into-another-units-data.md).

A named `static const float` is read from the unit's own copy, never from a shared `__real@`
([11-21-0836](2026-11-21-0836-constants-in-another-files-block-are-literals-and-limits-makes-every-numeric-limits-constant.md)),
so its row is a `__local_` row like any other static's and goes stale the same way.

A caller that switches to its definition's signature leaves a stale row too. When a declaration copy goes home and a
caller takes the definition's types, the call names a new decorated name (`?CdStreamInit@@YAXH@Z` for Game.cpp's old
`?CdStreamInit@@YA_NH@Z`), and the old name's row in the caller's `config/aliases` file then does nothing. aud48 (#4090)
found 17 such rows with `stale.py` over the three links: 7 left by hom's #4083 and osw's #4084, 3 by xpr's #4086 and 7
by sti's #4078. Removing them took exactly 15 lines out of the linker script (a name with rows in two units is one
line), with the exe the same. So remove the old name's row in the PR that changes the caller, and run `stale.py` to find
it. A C-linkage name (`extern "C"`) has no decoration to change, so rwd's #4094 left no rows.
