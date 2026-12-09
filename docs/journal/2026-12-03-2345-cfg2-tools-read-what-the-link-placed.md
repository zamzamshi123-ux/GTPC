# 2026-12-03: the tools read what the link placed (cfg2, #4886)

**Done.** Step (e) of #4886's design, as ruled ("names, addresses and sizes come from LINK's map and the objects"):
`tools/placed.py` says what the matching link placed from `src/`'s objects, and the tools that only wanted names and
addresses read it instead of `config/matched/` and `config/data/`.

- **Functions** come from LINK's map (`build/link7/gta_sa.map`): each function symbol an object of `src/` defines, with
  the file it's compiled from (the object's stem). Its 19,150 names are at exactly `config/matched/`'s 18,645
  addresses; the 505 addresses with two names are a scalar deleting destructor with the vector one folded into it,
  and `by_address()` names them by the `??_G` (matched/ had the `??_G` at 255 and the `??_E` at 250, the order the
  map lists them in going either way).
- **Slots** come from the link's PDB (LINK's `/DEBUG` output, `build/link7/gta_sa_*.pdb`): its DBI stream has a
  section contribution for each section of each object LINK placed. A slot runs to the next contribution, the next
  function of the map (7 functions of `.asm` files share one section) or the next section (`_rwcseg`'s last function
  runs on to `.rdata`'s page). That's `config/functions.csv`'s size for all 18,645 functions. Funclets: all 1,724
  funclet slots are matched/'s `funclet_size`.
- **Data**: the map lists only public data, and `config/data/` mostly listed statics (RenderWare's `_rcsid`s, the
  `_MAX_HORIZ_MOUSE_ACCEL` copies, function-local statics). Each data section of an object is found among its object's
  PDB contributions by size, kind (code/data/bss, read/write) and the contribution's data CRC (CRC-32 from 0, no final
  inversion), anchored by any symbol of the map in it; sections with identical bytes are told apart by where their
  relocations go in LINK's exe (`.CRT$XCU`'s pointers against a 24-byte `.data` table of zeros, CutsceneObject.cpp),
  then in the object's order. What's associated with a COMDAT (funclets, its EH table) is placed only with it. The
  10,664 sections found are `config/data/`'s 10,664 rows but one at the same address under another literal name
  (`??_C@_06HIGC@1?40?412?$AA@`, which config/libraries/ names too), plus its commons (the map's `<common>` symbols
  the objects declare). It takes about 2 s.

Moved onto it: `export-symbols.py` (all four outputs, `--literals` too, byte for byte as before) and through it
`linksymbols.py` (`build/gta_sa.symbols.txt` and the normal exe's, byte for byte), `count-windows.py`'s
fragile units, `line-diff.py` (and `line-diff-fixup.py`) for an address's source and name (`--drafts` went: nothing
is a draft once the link is the record), `check-relocation.py` (function starts from the contributions and the map,
the import tables bounded by src/'s functions and data: its output and `build/unmoved.txt` are as before), and
`reorder.py`, whose renaming of config/'s guard rows has nothing left to rename.

**Next.** securom.csv carries the 204 dual and equivalent rows' status, source, symbol, sizes, kind and ranges, and
try-func.py, report.py, securom.py and dual.py stop reading `config/matched/`; then build.py and link7.py, and the two
folders go.
