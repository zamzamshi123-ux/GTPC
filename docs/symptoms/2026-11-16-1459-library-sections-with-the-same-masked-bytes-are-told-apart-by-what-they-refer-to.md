# Library sections with the same masked bytes are told apart by what they refer to

Family: tools

**Symptom:** with relocations masked, many small sections of VS.NET 2002's LIBCMT.LIB and LIBCPMT.LIB match the same
place in the exe, and a scan that takes the first or only fit names them wrong while the build still matches, as each
reference is pointed at whatever the asm has at its target. `_tell` (`push 1 / push 0 / push [esp+0Ch] / call _lseek`)
fits `_ismbbkalnum`'s slot at 8352a1; `std::char_traits<char>::copy` (`jmp _memcpy`) fits `operator new[]` (821195,
`jmp operator new`); the CRT's `mov eax, [x] / ret` getters (`__getmaxstdio`, `___pctype_func`, `localeconv`,
`_query_new_mode`, ...) fit each other's slots, eight of them at each of five addresses; every scalar deleting destructor
of the C++ library fits every other, and `_fopen` fits `_wfopen`. IDA's names are no help for data: it labels the CRT's
`__ctype` `__wctype`, and puts `_getenv` on `__getenv_lk` (824046) and `_ungetc` on `__ungetc_lk` (83375d).

**Try:** keep a section only when something says it's that one and not the others whose bytes are there too: one of its
references that the others don't have (operator delete, which every deleting destructor calls, doesn't count) going to
where placed code defines that name, or to compiled code of that name; a reference from placed code, or from its member's
own data (setlocal.obj's `__lc_category` table puts `___init_collate` at 830594), to its name there; being next to code
of its own member in the member's section order; or, for one 32 bytes or more or with other code of its member placed, a
reference to the same thing at the same place as other placed code. A section that fits elsewhere too and has none of
those stays in asm. A member's twins (the seven `PFromRva` instantiations in DELAYIMP.LIB's `delayhlp.obj`, `__ld12tod`
and `__ld12tof`) go in the member's order, as the linker keeps it.
