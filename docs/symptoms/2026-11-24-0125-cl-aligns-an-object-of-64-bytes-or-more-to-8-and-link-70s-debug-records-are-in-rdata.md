# cl aligns an object of 64 bytes or more to 8, and LINK 7.0's debug records are in .rdata

Family: data

**Symptom:** a `const` struct of 26 char arrays (0x144 bytes), defined after Camera.cpp's own `.rdata` constants,
came out at offset 0x98, where the original has the strings at 0x94. The section went from 4- to 8-aligned.

**Why:** cl 13 aligns a global or static object of 64 bytes or more to 8, whatever its type's alignment. That covers
a struct of chars, and `#pragma pack(4)` changes nothing. A smaller object goes on 4 (a scratch compile: 56 + 4 bytes
at 0x4c, 64 at 0x8). A char array of fewer than 64 bytes is padded to 4, as the string literals are.

**Try:** to lay out data cl puts on 4 in the original, use objects under 64 bytes each.

**And:** asm/'s 858380 (0x1c zeros) and 88df44 (0x6c zeros) are what a `/DEBUG` link with LINK 7.0 writes, zeroed
after it. The debug directory comes first in the `.rdata` group, right after the IAT. The CodeView record (RSDS) is in
`.rdata$debug`, between the `.rdata` group and `.rdata$r`. LINK needs MSOBJ10.DLL (VS.NET 2002's COMMON7/IDE) for
`/DEBUG`. The cracked exe's moved debug directory gives the record's size as 0x69 bytes, an 80-character PDB path.
