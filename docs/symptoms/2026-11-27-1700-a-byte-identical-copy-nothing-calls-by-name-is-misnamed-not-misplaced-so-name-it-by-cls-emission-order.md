# A byte-identical copy nothing calls by name is misnamed, not misplaced, so name it by cl's emission order

Family: tools

**Symptom:** cpo's census (seq2, #3750) puts a unit's inline copies out of the original's order, and no source order
explains it. AEUserRadioTrackManager.obj has `std::allocator<tUserTrackInfo *>` ahead of `std::allocator<char>` in the
original, where cl 13 always writes `allocator<char>`'s first: black-box units with `<vector>` (use order, definition
order, a global of the vector, `<string>` first, `<vector>` in a precompiled header) all give cl's order, because
`<stdexcept>`'s `logic_error` instantiates `basic_string<char>` before any vector. ColModel.obj has `CSphere()` ahead
of `CBox()`, where cl writes a class's implicit member constructors in member order (`CBox` first).

**Cause:** those copies' bytes are the same, and nothing compiled refers to them by name: `allocator<char>()` and
`allocator<tUserTrackInfo *>()` are both `mov eax, ecx; ret`, and so are `CSphere()` and `CBox()` (40f010 and 40f020
are `8b c1 c3`). `config/matched/` gives each of the original's addresses a name, and for such a pair the name was a
guess. LINK 7 lays out the same bytes either way, so the copy isn't out of place: its name is.

**Try:** `idgrp.py` (std's scratch, backed up in `~/.cache/gtasa-maintainer/std/`): per object, group the copies whose
bytes are the same with relocation fields masked and their targets compared by name, leaving out any name a
relocation in another section refers to (a caller, a vtable). Give each group's original addresses to its names in
our emission order, and keep the renaming where it puts fewer copies out of order. Only the `symbol` column of the
`config/matched/` rows changes; the build still matches, as the bytes at each address are the same. Leave a renaming
out where a row's name has other evidence (PedAttractor.obj's `_Ptr_cat`s follow the element types' declaration order,
docs/symptoms/2026-11-07-1509-*).

**Measured** (std, #3750): with the source moves of the same PR, AEUserRadioTrackManager.obj 11 → 1 copies out of
order, TimeCycle.obj 4 → 2 (`CColourSet()` and `CTimeCycleBox()`), ColModel.obj 2 → 1. The image doesn't change.
