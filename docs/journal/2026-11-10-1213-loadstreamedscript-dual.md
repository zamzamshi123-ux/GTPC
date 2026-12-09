# CStreamedScripts::LoadStreamedScript dual

470840 was a draft put down to the crack's swapped base and index, but #1491's run had it as "both differ": cl 13 and
VC10 both stored `new`'s result before reading the size again, where the compact exe and Steam's 476040 push the
arguments first and store just ahead of the call. Keeping the memory in a local and passing it to `RwStreamRead` gives
both, with no `pScript` pointer: cl 13 is equivalent (the swapped base and index are all that's left) and VC10 matches
Steam, so it's recorded dual.

`AddToListOfConnectedLodObjects` (470980) stays a draft. Steam keeps both `loop` and `free_index` on the stack, writing
them every pass. It wasn't tried here.
