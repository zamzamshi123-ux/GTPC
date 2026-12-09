# cl lists a function's new externals after it, last used first, so the IAT follows the functions' order

Family: tools

**Symptom:** LINK's IAT has a DLL's imports in another order than the original's (lnk4's 7 slots): AEPCTrackLoader.cpp
asks for `lstrcatA` before `lstrcpyA`, osw.cpp for `GetWindowRect` after `SetWindowPos`. cl 13 writes each function's
externals into the symbol table right after the function's own symbol, the ones no earlier function named, in reverse
of the order its code uses them (LoadStreamPackTable uses CreateFileA, GetFileSize, Malloc, ReadFile, CloseHandle and
the table has CloseHandle first). LINK meets the names in that order (docs/symptoms/2026-11-23-0429-link-meets-*), so
the IAT and the import thunks follow the order cl emits the functions in: osw.cpp's psGrabScreen was defined after
psSelectDevice, where the original has it after psTimer (7452b0), and AEPCTrackLoader.cpp's ReadTrackHeader comes out
last, where the original has it fifth.

**Try:** compare the object's function order with config/functions.csv's for the file that asks out of order. A
function defined elsewhere than the original's place moves (osw.cpp's psGrabScreen after psTimer: 7 slots to 2). A
function held to the end of the unit needs what held it: ReadTrackHeader's `delete stream` inlines the compiler's
`??_GCAEDataStream`, whose IL the front end only writes at the end of the unit, unless a `delete` of that class was
parsed before (an inline nothing calls does it: lnk5's scratch unit). With ReadTrackHeader in place (tried without its
delete) the object asks for lstrcpyA, lstrcatA, lstrlenA, the original's order. What the original's unit parsed with
a `delete` of a CAEDataStream ahead of ReadTrackHeader isn't known.
