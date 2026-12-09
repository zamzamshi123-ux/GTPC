# 2026-11-18: SecuROM's bytes only in asm/securom/, and the rewritten functions' asm gone (hd27)

The user: "we should end up with no asm files with game's code and just these patches instead". After a scope change,
each rewritten function's bytes come from its cl code re-encoded by the pass (ML since hd26's #3163), and what else the
compact exe has in its slot "can live in asm files no problem".

**Done:**
- `asm/securom/<address>.asm`: SecuROM's bytes in each slot that has any, `org`/`db` lines at slot offsets with a
  comment saying what each piece is (the table's `tail` or sequence). 85 files, 91 pieces, 439 bytes. Taken once from
  the asm objects (checked equal to the compact exe's slots), and written by `securom.py` from the compact exe since.
  `tools/securom_bytes.py` parses and writes them; the grammar is comments, `org 0<hex>h`, `db 0<hex>h, ...` and
  `end`, and nothing assembles or links them. `ci-pr-files.py` refuses any other line, overlapping pieces, or a name that
  isn't `<address>.asm`.
- `securom.py`: `apply()` takes the sequences and tails from `asm/securom/` (`asm_objects`, `external_names` and
  `asm_slot` are gone), checks every piece is used where the table says, and compares each slot with the compact exe
  only where it's there. `generate()` finds sequences and tails against the compact exe's slots and writes the table and
  the folder; without the compact exe it keeps both and only checks they apply.
- 45c4b0 (`CPlayerPedData::operator=`): `find_sequences()` allows a run of cl's instructions with no branch to be left
  out for nothing at the offset `config/crack-nops.csv` has. Its row is now `219-298,5c-db=5c-5c`, so all 204 dual and
  equivalent functions go through the pass (29 with sequences, 71 with tails).
- The patched build takes the 9 equivalent functions through the pass too (`securom.not_patched`), its sha256
  unchanged. `make-patch.py` does the same in its links, and a dual function it refuses would go through the pass
  rather than its asm. `check-relocation.py` and `verify-cache.py` place them as the builds do.
- Removed the 204 functions' asm from `asm/text/`, and their 8 funclets' (41c760, 444530, 445c30, 45cea0, 4650f0,
  46af50, 470150, 49ca50): `git ls-files asm/text | wc -l` 294 -> 82. Left: the 77 HASP functions (third-party,
  allowed to stay asm), the drafts 4629e0 (`CRoadBlocks::GenerateRoadBlocks`), 6513a0 and 759790
  (`TriStripStripTris`), and the funclets of the first two. No rewritten function without a matched row had an asm
  file left.
- `build.py` stops with a clear message if a function has no asm file and neither build links it from `src/` (a dual
  or equivalent function the table refuses).

**Learned:**
- hd26's ML pass gives the same table and the same `asm/securom/` bytes as the rules did, 45c4b0 included: the rebase
  changed neither.
- Without any game exe (a worktree-local `deps/` without `compact/`, `game/` and `steam/`, every asm object deleted
  first so all of `asm/` was assembled again): `build.py` matches both targets, `build/gta_sa_original.exe` sha256
  `23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419`, and `securom.py --check` gives the same table.
- The stubs, measured before the scope dropped the slot model (scratch only, nothing kept): 723 distinct targets in
  moved slots are reached by an `e9` from a patched function's site, one site each. 509 are one instruction then a `jmp`
  back to the end of the instruction the site's jmp replaced; that instruction is in the compact exe there in 506, and
  in the other 3 (531f2b, 59525b, 451f3e) it's SecuROM's form of cl's padding or of 451b70's `cmp`, where the compact
  exe has nops or the shorter form. The site's `e9` is up to 6 bytes into the instruction it replaced (236 one byte in,
  130 two), the bytes before it nops. The other 214 are multi-instruction (`push`/`pushfd` first, `jmp` or `ret` last).
  So the tails' stub bytes would be computable from cl's code for the one-instruction stubs only.

**Next:** a function recorded as dual or equivalent from now on gets its sequences and tail from `securom.py` run with
the compact exe; its `asm/text/` file can then be removed by hand.
