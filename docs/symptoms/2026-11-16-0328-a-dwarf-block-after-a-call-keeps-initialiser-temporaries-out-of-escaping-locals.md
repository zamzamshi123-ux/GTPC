# A DWARF block after a call keeps initialiser temporaries out of escaping locals' slots

Family: locals

**Symptom:** a frame draft whose escaping locals (passed by reference to a call) are live with the temporaries of their
own initialisers, so those temporaries can't share their slots, where the original's frame has each such local in one
slot with an earlier temporary. `CCam::Process_DW_BirdyCam` (51b850): `scanPos1 = dst + targetForward * range1 * k`
and `scanPos2 = ...` before the two `FindObjectsInRange` calls; the original packs scanPos1 with the first product's
`$T` and scanPos2 with the other, and its whole frame (two 512-byte arrays' order, `this` alone) follows from that.

**Try:** read libGTASA's lexical blocks (`tools/locals.py`): a `{` holding the locals but not an inlined call that comes
just before them in the same `if` body is a nested block Android's text dropped. Escaping locals are live from their
block's first call, so a block starting after `gHandShaker[0].Reset()` makes the scan positions live only from the
first search on, and both initialisers' temporaries come before that. 51b850 went from 80 differing lines to 2 with
the block alone (no tag needed: the DWARF backs it). Splitting each search into a block of its own is wrong: the two
positions then stop being live together and share one slot.
