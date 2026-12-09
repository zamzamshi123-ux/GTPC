# 2026-11-20: datall, a map of the data left in asm/ (#2746)

**Done:** `tools/data-map.py` and its output, [docs/data-map.md](../data-map.md), generated on 5a16b4641.

The tool cuts what asm/data, asm/rdata and asm/bss still have at the asm's labels and gives each piece:
- **an owner**, from the first of these that says anything:
  - a compiled section data-coverage.py finds on its bytes;
  - libGTASA's DWARF, where the label's name is a variable with a location in one compile unit;
  - the placed sections (code or data) whose relocations point into it, when they're all one unit's;
  - the placed input sections on either side of the asm run, when they're the same unit's;
  - libGTASA's compile-unit order, when exactly one unit sits between the two neighbours (fm9's lever);
- **a name**, the label when it's a real one, demangled;
- **a status**:
  - `placeable`: found with the original's bytes, or a name that only lacks its definition;
  - `order`: the owner's section is found, but in another order or with other values. `--bss-order` adds
    bss-order.py's verdict for each owner (it caches the verdicts in build/, keyed by the source's text);
  - `count`: what's missing needs a declaration in a header that a count-fragile unit reads. For a piece with no
    name, the candidates are the variables libGTASA's unit of the same file defines and our source doesn't mention;
  - `inlines`: a `.bss` name that a header's inline code reads (#3382);
  - `unknown`.

Stats.cpp's lists (008cd8a0) and asm/imports aren't counted. From c9b0a8 to the end, `.bss` is the linker's commons
area (dat5), and it's marked as such.

**The totals** on 5a16b4641:

| section | files | placeable | order | count | inlines | unknown | all |
|-|-|-|-|-|-|-|-|
| `.data` | 59 | 0x99 | 0x82c | 0x18e | 0 | 0xe7e | 0x18d1 |
| `.rdata` | 78 | 0xf6 | 0x764 | 0x6c | 0 | 0xb20 | 0x13e6 |
| `.bss` | 94 | 0x1278 | 0xda645 | 0x269 | 0xe2 | 0x7eef | 0xe3af7 |

Almost all of `.bss` is `order`: the owner's own section is compiled, but its symbols don't land where the original
has them. streaming.cpp has 0x81460 of it and AnimManager.cpp 0x10130, then pathfind, WaterLevel, zonecull,
PC_PlantsMgr, pickups and ClothesBuilder. Of `unknown`, 0x44f2 bytes have no owner at all.

**Limits:**
- "Declared" means that the class's header has the identifier, or that a header has an `extern` for a file-scope
  name. That's text, not a parse.
- A label inside a bigger object (IDA's `unk_` inside `ThePaths`) is its own piece, so a big object shows as several.
- The bss-order verdict counts the longest rising run of original addresses in the file's own section. It doesn't
  count what the original has and our source doesn't define.
