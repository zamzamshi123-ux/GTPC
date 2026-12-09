# The non-matching ld link sends labels of unplaced data to whatever comes next

Family: tools

**Symptom:** `tools/link7.py --nonmatching --check` compares LINK's non-matching exe with build.py --nonmatching's
(the same objects, linked by ld), and about 800 pointers of ld's go somewhere LINK's don't, all through a name of
config/labels/ on a block of data: d3d9raster.cpp's reference to `unk_c9bf44` (`__placed_dc9bf00 + 0x44`,
d3d9device.c's `_RwD3D9DeviceCaps` block) is 0xc6e007 in ld's image, where the block is empty (`__placed_dc9bf00 = .`
then `. = (__placed_dc9bf00 + 0x0)`) and bapipe.c's 4 bytes of `.bss` happen to be. The non-matching link doesn't
place config/data/'s blocks, but the script still defines their labels at the block's start plus the offset, so a
reference that goes through config/aliases/ to such a label lands on another object's data. LINK's weak externals
send the same names to the definitions themselves.

**Try:** nothing in the matching build: it places every block. For the non-matching ld build, the labels of a block it
doesn't place would have to follow the block's own symbol (the row's) rather than the empty slot; until then the LINK
non-matching exe is the one whose data references are right. `--check` counts these apart from real differences.

**Fixed (#3757):** the empty blocks were all commons (config/data/ rows of a C global with no value, which has no
section): build.py gave a common's room as its size times `padded`, so 0 in the non-matching link. It gives the row's
size in both links now, which the matching one already had, and the labels land in the room, where the common's
own name (aliased to the block's first label) is too. `link7.py --nonmatching --check` finds 0 such pointers and fails
on any.
