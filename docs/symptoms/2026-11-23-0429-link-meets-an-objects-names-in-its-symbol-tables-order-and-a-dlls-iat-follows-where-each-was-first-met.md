# LINK meets an object's names in its symbol table's order, and a DLL's IAT follows where each was first met

Family: tools

**Symptom:** `postlink.py`'s iat pass refused `link7.py`'s link with 55 of KERNEL32's and USER32's slots in another
order than the dump's: HASP4's `GetModuleHandleA`, `GetProcAddress` and `LoadLibraryA` came 0x40 to 0xc0 later in
the IAT than the original has them, right after `GetTickCount`, and their thunks moved with them (81e406 in the
original). HASP4 calls the thunks by asm/'s names, which only `config/aliases/` joins, and link7.py's weak externals
for those names were all in aliases.obj, after every object: LINK met `_GetProcAddress@8` and the others there, and
pulled their import members (so their IAT slots and thunks) after every name the game's objects ask for directly.
Within one object the order is its symbol table's: the same three in one object written in reverse order come out
reversed in the IAT.

**Try:** put each weak external in an object of its own right after the first object that asks for its name
(`link7.py`'s `placed_aliases`), as the original's object asked for the real name itself. HASP4's 77 objects of
asm/ were one object: with its three names after the last of them, sorted (the IAT's order; ML 7 itself writes
externals in declaration order), the IAT has 7 slots out of the dump's order, not 55. The 7 are game objects' own:
AEPCTrackLoader.cpp asks for `__imp__lstrcatA@8` before `__imp__lstrcpyA@8` (symbol table entries 10 and 11, though
the source calls lstrcpyA first everywhere) where the original's asked for lstrcpyA first, and osw.cpp asks for
`GetWindowRect` after `SendMessageA` where the original's asked for it after `ShowCursor`.
