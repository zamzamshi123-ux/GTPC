# Unused DWARF locals in a loader mobile rewrote name PC's live counter and buffer, when their types pick them out one to one

Family: locals

**Symptom:** a PC function reads a file a byte at a time, and Android's version reads it in one call. libGTASA's DWARF
for it still lists locals that mobile's code doesn't use, such as a counter, a size and a one-character buffer, while
ours has a counter and a buffer with other names and types. `CKeyArray::Load` (69f490) had `UInt32 I` and `char c`, and
the DWARF has `C`, `SizeRead` and `CharacterFromFile` (95-97), none of them read by mobile's one-call body.

**Try:** take the DWARF's names and types for PC's live locals, provided each type matches one PC local and no other.
Mobile kept the declarations and dropped the loop. spl3 (#3768) found this with dwl.py, which reads the DWARF without a
splice
([11-21-1436](2026-11-21-1436-a-function-no-sweep-could-splice-is-invisible-to-every-re-sweeps-new-items-so-list-the-never-compared-ones-and-open-them-with-a-view-struct-prelude.md)).
It landed three loaders with the same bytes: `CKeyArray::Load` (text.cpp:41-45), `CData::Load` (69f5d0, DWARF 410-412,
text.cpp:128-132) and `CText::ReadChunkHeader` (69f940, DWARF 991-993: `CharacterFromFile`, `UInt16 loop`,
`SizeRead`, text.cpp:314-316):

```cpp
bool8 CKeyArray::Load(const UInt32 Bytes, int32 FileId, UInt32 *pNumCharsRead, bool8 LoadFromMemoryCard)
{
    Int32 C;
    Int32 SizeRead;
    Char CharacterFromFile;
```

`CMissionTextOffsets::Load` (69f670) is a lead of the same kind that hasn't been tried. Its DWARF has `loop`, `loop2`,
`check_value`, `UInt32AsCharacters`, `SizeRead` and `CharacterFromFile`, where ours has `pEntry`, `pDest`, `j`, `k`,
`Offset` and `c`, so it needs the byte loop rewritten. In `CText::Get` (6a0050) the pairing doesn't hold: mobile's
GxtChar clear loop is new code, and its unused `ErrorString[25]` is PC's sprintf buffer.
