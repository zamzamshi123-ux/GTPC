# A CSE'd member address's first piece runs down the light path of a branch to its next use and loses the registers

Family: locals

**Symptom:** a function that takes a member's address (`GiveUsAPickUpObject(&pObject, -1)`) gets a CSE temporary for
`this + 4` at the prologue (`lea ebx, [edi + 4]`). The original holds `this` in ebx and the temporary in ebp through
the first part of the function; ours has `this` in edi and the temporary in ebx, which moves every register after it.
CPickup::Update (457410), 281 bytes.

**What cl 13 does:** both ranges are dropped in the first colour pass and split. The split log (helpers/s1d's
splithook.py) gives the temporary's first piece the first part's blocks plus the blocks of the branch's light path
(the camera and save-game tests, reached by a jump from the last block of the first part) up to its next use, where
`this + 4` is rebuilt; on the heavy path (the bribe arm's distance test) the piece is cut at once. Coloured after the
light path's ranges have taken esi, edi and ebp, it finds only ebx free, and `this`, picked next with `prefer: ebx`,
gets edi. Deleting the later test that reads the member through the temporary (wrong program), or moving it after a
test with calls, gives `this` ebx in the first part as the original does (the first part's differences drop 31 -> 10).

**Try:** when a CSE'd address temporary takes the register that `this` wants, look in the split log for which blocks
its first piece covers, and run deletion probes on the uses at the end of that piece; the requirement is then that
the use there doesn't join the first piece. Not solved for 457410: the probes that work change the program.
