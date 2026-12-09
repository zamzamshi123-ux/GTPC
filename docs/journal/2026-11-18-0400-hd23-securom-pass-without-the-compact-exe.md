# 2026-11-18: the SecuROM pass without the compact exe: tails and sequences from the asm objects (hd23)

The user: "we shouldn't need the original compact exe to build this". #3157's pass read 65 tails from
`deps/compact/gta_sa_compact.exe` and left 29 functions with SecuROM's sequences on asm/.

**Done:**
- `tools/securom.py` takes what no rule gives from the function's own assembled asm object (`build/obj`, which the
  build assembles anyway), with its relocations done against the link's map (`read_map`, `asm_slot`). Nothing reads a
  game exe to build any more.
  - *Tails*: the `tail` column is now the slot offsets they're taken from (`90-91`), not `compact`.
  - *Sequences*: `find_sequences()` aligns the rules' output with the asm instruction by instruction (difflib on
    mnemonic and operands, branches by kind) and records each difference as `near@<cl offset>` or
    `<cl low>-<cl high>=<asm low>-<asm high>` in a new `sequences` column. `layout()` (the old `rewrite_moved`) puts
    them in and lays the branches out again round them. Each one may take out at most one of cl's instructions, pads
    aside, for at most 16 bytes of SecuROM's; anything bigger refuses the function.
  - `slot_bytes()` checks every slot against the asm object byte for byte, in the build and in `securom.py`: the code,
    each splice at the asm's own offset, the tail's extent, and nops after it. `securom.py` also compares the whole
    build with the compact exe where it's there (an extra check only, and stricter than before: nothing may differ
    outside the refused functions); without it, it still writes the table. Funclets are checked against their asm
    objects, and their fill comes from `config/matched/`'s `funclet_fill`.
- `build.py` no longer reads the compact exe for the pass (only `compare()` and `patched_original()` do, as before
  #3157), and its last line counts the functions with sequences. `report.py --summary` counts them as
  `complete with SecuROM sequences from asm/`. `ci-pr-files.py` validates the new columns.

**Learned:**
- 203 of 204 now link from `src/` (194 of 195 dual, 9 of 9 equivalent): 28 with sequences, 70 with tails. The one
  left is 45c4b0, `CPlayerPedData::operator=`, where the crack nopped a SecuROM check and the maker dropped the nops (46
  of cl's instructions from +5c): not a sequence, so it's rightly refused.
- The maintainer's lead (tails as the end of a longer layout): no layout predicts them. Tried all branches near, the
  branch-sizing pass stopped after one round, zero displacements kept, jmp pads kept, cl's own branch sizes, and
  combinations: 1 of 65 hits (470960, whose single tail byte is `c3`, by chance). But the extent is exact: in all 70
  tails SecuROM's bytes go from the end of its code to the end of cl's code, then nops. Those bytes are unique in the
  exe (searched) and are SecuROM's stubs (`e9 xx xx fb ff` jumps back into `.text`), so the asm stays their source.
- Sequence kinds in the 28 (40 sequences): 12 branches laid out near, 15 long pushes, 8 dropped pads (single nops, `eb 03` with its
  pad, and 464c90's pad alone with SecuROM's `eb 00`), 3 pads put in (`mov esi, esi`, `mov ecx, ecx`, 49af10's
  `shr ebp, 0`, which takes the branch to the instruction it goes before), 470510's folded `cmp` (3 bytes of cl's for 11
  of SecuROM's) and 406460's `31 c0` (the 4064d1 the base table already lists).
- ld's map shows an object's symbol without its leading underscore (`ZN7CReplay4ModeE`), but a script assignment as
  written: `read_map` takes both and drops a name that could be two addresses (none do).
- Without any game exe (`deps/` without `compact/`, `game/` and `steam/`, and the 204 asm objects deleted first, so
  assembled again from `asm/`): `build.py` matches both targets, `build/gta_sa_original.exe` sha256
  `23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419`, with 203 from `src/`. `securom.py --check` gives
  the same table there.

**Next:** 45c4b0 stays asm unless a source form for the missing nine bit copies is accepted with a FAKEMATCH tag.
