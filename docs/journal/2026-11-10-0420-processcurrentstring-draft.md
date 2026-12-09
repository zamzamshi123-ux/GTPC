# CFont::ProcessCurrentString, a draft (#304)

**Done:** `CFont::ProcessCurrentString` (`71a220`) is a draft, 0x3c1 bytes against 0x3c0. It's Android's without the
Japanese text and the punctuation test before a line break, with `char` strings and a 256-byte `NewTempChars`, and a
colour token carried to the next line always goes into `NewTempChars` through the file's `AsciiToGxtChar` and
`GxtCharStrcat`, both inlined, where Android first tries to write it in place. `GetNextSpace` and `GetHeight` inline
as in the original. `CFont::RenderString` is declared in font.h under `#ifdef NONMATCHING`, with an alias row, as only
the draft calls it.

What's left is the start: the original zeroes NumberLines and NumberSpaces first, keeps FirstWord in `bl` and tests
`*pNewStringChars` twice on the way into the loop. cl keeps FirstWord in a frame slot, uses `ebx` for 0 and jumps
into the loop. `bool`, `UInt8`, `Int32` counters, zeroes at the declarations and an extra local didn't move it.

**Next:** the loop's entry: try a `do`/`while` behind an `if`, or the loop's locals declared inside it.
