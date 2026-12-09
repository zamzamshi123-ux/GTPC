# 2026-11-10: eleven inline copies compiled code already calls

**Done:** 454920, 459350, 4b8cc0, 406e80, 406f50, 41be60, 5e95b0, 5fe9c0, 610db0, 4633e0 and 463490, header inlines that compiled files emit and whose calls in compiled code already go to these addresses (`config/aliases/`), from the files that emit them.

**Learned:** comparing every function of `build/src/*.obj` with the asm functions' bytes, relocations masked, finds such copies under `sub_` and `dummy_` labels, which the name check can't tie to a name: an alias row from compiled code that already calls the address is what says which function it is.
