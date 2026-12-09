# A data row's size is its slot up to the next row, not its section's size

Family: tools

**Symptom:** a new `config/data/<unit>.csv` row for a small section, sized to the section, and the build stops
matching far beyond it. datK (#3707) first gave script5.cpp's 2-byte `.data` (`UInt16 DbgLineColour`, 8a61d4) the
size 2. What came after it slid (shopping.cpp's row is next, at 8a61d8), and 93078 bytes of the exe
differed. [decompiling.md](../decompiling.md#globals) says "A row's size has to be the section's", which is wrong for
this case.

**Try:** give the row the size of its slot, from its address to the next row or the next file's start, with the
fill byte for the gap. build.py places each section as `__placed_<addr> = .; "<object>"(<section>)` and then
`. = __placed_<addr> + <size>` (`placement`, tools/build.py:941-947), so the size is how far the location counter
moves, not what the section holds. It refuses only a section bigger than its row (tools/build.py:878-880), so a row
that is too small still links, with everything after it shifted. script5's row is now
`8a61d4,src/Game/Control/script5.cpp,_DbgLineColour,4,00` (config/data/Game/Control/script5.csv:6), with shopping.cpp's
row at 8a61d8. Collision.cpp's new row works the same way: `?Reds@@3PAEA` at 8a5b0c has size 16, the 3 bytes of
`Reds`/`Greens`/`Blues`, their pad, and the 12 that `gLimitPrecisionOfBinarySearch`'s old row at 8a5b10 had.
data-rows.py already sizes its rows this way ("its size running to the next one"). Hand-written rows need the same.
