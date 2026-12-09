# AESoundManager.cpp

#131: 44 functions of `CAESound` and `CAESoundManager` match from Android's source. Three are drafts: `Service` (0x46 bytes
short, not worked through), `GetRelativePlaybackFrequencyWithDoppler` (the original passes its floats through `fld`/`fstp`)
and `RequestNewSound` (one byte, a base and an index the other way round). `sub_4ef480`, a vector deleting destructor, stays
in asm, as nothing in this file emits it.

`sub_4efd30` and `sub_4efd60` are `CAESoundManager`'s inline constructor and destructor, emitted here for the global.
