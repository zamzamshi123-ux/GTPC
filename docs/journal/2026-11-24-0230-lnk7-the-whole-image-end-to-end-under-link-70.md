# 2026-11-24: lnk7, the whole image end to end under LINK 7.0, and what's left before it can replace ld (#3736)

**Job:** an end-to-end audit of `tools/link7.py`'s link against the compact exe, everything but function order
(#3750, taken as solved by `--emulate-order`) and the data sections dat2 had: the PE headers and section table,
.text, the IAT and delay-load tables, .bss, `.CRT$X*`, the EH tables and funclets, relocations, resources and what
postlink.py's passes write. Then a list of what's left before link7.py can replace GNU ld for the matching build.

**Done (link7.py):**
- `--emulate-copies` (with `--emulate-order`): the copies of inlines the original has nowhere are left out, marked
  `IMAGE_SCN_LNK_REMOVE` in the reordered object (`unplaced_copies`: a code COMDAT the reference link placed
  nowhere, none of whose names the original has). It stands for sources that don't write them out, as
  `--emulate-order` stands for sources in the original's order, so what's left is everything else. On 11a01b0b7 it
  leaves out two, `ScaleAllForced` (replay.cpp, #2781) and `rwD3D9RasterGetTopRaster` (d3d9raster.c, #2892).
- `--emulate-order` puts the funclets and EH tables of a COMDAT it gives another object's place where the original
  has that copy's (`copy_children`). cl makes them associative to their function, so LINK takes them with the copy it
  keeps, in its object's section order, and build.py's readied copies say where they go: a funclet by its function's
  address (`.x<function>`), an EH table by the `.d<address>` that refers to it. Without this each came after its
  object's other funclets and tables: carctrl.cpp's copy of `CTaskComplexLeaveAnyCar::Clone` (4211c0, the original's
  is carctrl.cpp's, ld's TaskCar.cpp's) put its table after carctrl.cpp's others, and the EH tables were out of order
  from 88e498 to the end (55,736 bytes that weren't pointers). Now they are all the original's, pointers aside.
- `--compare` also prints every place where LINK's address for a name minus the original's changes (`drift_points`:
  both maps' names, the reference link's labels and aliases, and C's commons, which LINK's map lists as `<common>`;
  a name that alone disagrees with its neighbours, a label inside a library member, is left out), and the whole
  file after every one of postlink.py's passes, the header's and the file's end too (`whole_file`,
  build/link7/gta_sa_full.exe): its length, headers, LINK's own data directories where they aren't the game's (the
  header pass writes the game's, so a table LINK put elsewhere is one the headers point past), and each section's
  differing bytes. section_drift only gave the first drift of each section.

**Measured** (`link7.py --emulate-order --emulate-copies --compare`; before is aa32d6fe4's objects, after is 11a01b0b7
with this pull request, #4014 (`.bss` statics) and #4016 (bapipe.c's common); #4005, #4007, #4009 and #4011 were merged
in between):

| | before | after |
|-|-|-|
| file length, section table, headers after the header pass | the original's (0x4f3000) | the same |
| LINK's import / delay-load directories | 4a1ff8 / 4a1ed8, 0xc early (.rdata's) | the game's |
| LINK's IAT directory | 0x37c bytes (its last zero), the game's 0x378 | the same; the header pass writes the game's |
| IAT pass, delay names pass, SecuROM pass | the dump's IAT applies; 2 padding bytes; 204 of 204 | the same |
| .text inputs in place (section_drift) | 96.22%, from 608f00 (the GetAnimLoop copies) | 97.93%, from 8370d0 (LIBCMT's mbtoupr.obj) |
| funclets (.text$x, 837170-848ed0) | 0x10 early, else the original's | the same |
| .rdata inputs in place | 28.84%, from 85a32c | 100% (the EH tables point at the funclets, 0x10 early) |
| EH tables, bytes that aren't pointers | 55,736 differ | none |
| .data | 100% | 100% |
| .bss drift points | 9 (cover, Draw, fluff, mblur, occlusion, event's asm/, protCheck, bapipe's common, the commons after it) | 3: fluff.cpp's -8 at c6e988, asm/'s event.cpp data -0xc at c8cdbc, protCheck.cpp +0x10 at c8cde8 |
| _rwcseg, _TEXT_HA, _rwdseg, .rsrc | 100% | 100% |
| .reloc, TLS, load configuration, debug | none, as the original (/FIXED) | the same |
| drift points, all sections | 46 (with aliases' blips) | 3 |

**Left before link7.py can replace GNU ld for the matching build:**
1. *Function order* (#3750): `--emulate-order` stands in for it.
2. *Two copies the original lacks:* `ScaleAllForced` (#2781) and `rwD3D9RasterGetTopRaster` (#2892), 0x40 bytes.
3. *LIBCMT's 2 bytes at 8370ce:* the original has `cc cc` between `_strupr`'s code (strupr.obj, 0x114 bytes) and
   `__mbctoupper` (mbtoupr.obj) at 8370d0. In deps/vc7's LIBCMT.LIB both members' `.text` are 1-aligned and LINK
   puts mbtoupr.obj right after, at 8370ce. Everything after it in `.text` is 2 early (the last thunks); the
   funclets, a group of their own aligned to 16, are 0x10 early, and so are the initialisers (.text$yc, $yd) and every
   pointer to them: the EH tables (.rdata) and `.CRT$X*`'s initialiser table (.data). No input says where the 2 bytes
   come from: another build of the member, or a member LINK pulled between them.
4. *.bss:* fluff.cpp's 8 bytes nothing refers to at c6e980 (no Android global fits), and event.cpp's `.bss`, still
   asm/'s 00c8cdbc (docs/data-left.md): LINK has asm/'s 0x2c and event.cpp's own 0x18 of header constants. The
   original's event.cpp section starts at c8cdb8, where WeaponInfo.cpp's ends, so Android's 20-byte
   `LastFiveKeyPresses` fits ahead of the header constants.
5. *The link itself:* link7.py is a measurement. Replacing ld needs a mode that links the real objects (no
   `--emulate-*`), runs postlink.py and checks config/gta_sa.sha256, and build.py calling it.

Nothing else differs: with the four above emulated or fixed, the image is the original's but for the pointers they
move.

**Learned:**
- An EH table and its funclets follow their function's COMDAT under LINK, so a copy taken from another object
  takes them along, in that object's order.
- A row's config/aliases label can hide a section laid out differently inside (cover.cpp's `m_aPoints`): LINK goes by
  the object's own symbols, so the drift points catch what ld's script never needed.

**Gates:** see the pull request.
