# An address-taken local's initialiser stays on its side of a call

Family: order

**Symptom:** moving an assignment past a declaration keeps cl 13's bytes almost everywhere, but not past one with an
initialiser whose address is passed somewhere later: in `CDirectory::ReadDirFile` (532350), moving `fid =
CFileMgr::OpenFile(pFilename, "rb");` below `char tag[5] = "";` changes the code (dcl2, #3569).

**Why (cl 13, small cases at the game's flags):** an initialiser is a store to the local's frame slot. When the local's
address is taken anywhere (`tag` and `&n` passed to `Read`), the store is kept, and it is never moved across a call:
with `char tag[5] = "";` after the `Open` call, the `xor eax, eax; mov byte ptr tag, al; mov dword ptr tag+1, eax` goes
after the call, right before `Read`'s pushes; written before the call, it goes ahead of `Open`'s pushes. `int n = 7;`
with `&n` passed later does the same (`mov [n], 7` before or after the call, as written), and so does `n = 7;` as a
statement. Splitting the declaration from the store (`int n; n = 7;`) changes nothing. A local whose address isn't
taken has no store to place: `int n = 7; ... Use(n)` gives `push 7` wherever it's declared.

**Try:** keep such a declaration on the side of each call that the original's code puts its stores on. Every other
local can go where libGTASA's DWARF declares it. In 532350, libGTASA has the `OpenFile` call on line 78 and `tag`
declared on 82, after it, which is our order: it needs no change.
