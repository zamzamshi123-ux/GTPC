# data-map's `count` status can be wrong: an unnamed label is often an array or struct element read at a fixed address

Family: tools

**Symptom:** `data-map.py` marks most of a file's section `count` (a name our headers don't declare, in a header that
count-fragile units read, so declaring it would move their symbol numbers), and the section looks blocked by count
windows.

**Try:** before paying for any declaration, check what each unnamed label is. An access at a fixed address into one of
the file's arrays or structs gets a label of its own in the asm, and data-map counts it as a missing name.
datB (#3642) found that for most of cheat.cpp's and Pad.cpp's `.bss`: the labels were elements read at fixed offsets
(`CCheat::m_aCheatsActive[n]`, single keys of `CPad::NewKeyState`), and nothing new had to be declared for them
(datB's journal entry in #3642). Only one real name was missing, cheat.cpp's 4 bytes at 969190, which are Android's
`CCheat::m_nLastScriptBypasstime` (libGTASA's cheat.h:197). Map each label's address into the file's objects
(Android's definitions, start plus size) before counting it.
