# An object's `.data` and `.bss` are two runs under LINK, so compare the data by input section group

Family: tools

**Symptom:** `link7.py --compare` said 239 of 352 objects had their `.data` public symbols laid out as the
original's, and `--emulate-order` moved it by 4, where it moved `.rdata` by 46. The objects it counted out were mostly
whole and right: Clock.cpp's `daysInMonth` (`.data`) sat 0x3568 further from its `.bss` statics than the original
has it, and nothing else of Clock.cpp's was out of place. LINK groups the input sections by name and lays each group
out object by object (its map's list: `.CRT$X*`, `.data`, `.didat$5`, `.bss` in output section 0004), so every
object's `.data` is in one run and its `.bss` in another, 0x3b9534 bytes on; counted together they agree only if
every object between has the original's sizes. `.rdata` holds `.rdata`, `.rdata$r` and `.xdata$x` the same way.

**Try:** compare by the group each symbol is in (from the map's section list): `.data` 216 of 218, `.bss` 239 of
241, `.rdata` 268 of 337 (`data_layout`, build/link7/data-layout.txt). To find a misplaced object's cause, sort all
of a group's symbols by the original's address and cut them into runs of one LINK object: an object's runs but its
longest are data the original has among another object's (AnimManager.cpp's bone-name strings after
AnimManagerData.cpp's, which put ConvertBoneTag2BoneName in AnimManagerData.cpp), and a shift that changes only by 4
at a double or a 64-byte `.bss` object is the alignment phase of what's before.
