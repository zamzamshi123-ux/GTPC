# 2026-11-18: the SecuROM pass is an ML 7 re-assembly of cl's code, not hand-written rules (hd26)

The maintainer and the user found that SecuROM's moved bodies were disassembled and assembled again by an ML 6/7-era
MASM: the text a disassembler prints for cl's code, assembled by `deps/vc7/BIN/ML.EXE`, gives SecuROM's encodings
(`8d 24 24`, `88 14 31` for cl's `88 14 0e`, `38 da`, `66 83 f8 01`), where ML 10 gives cl's `3a d3`. The job: put ML in
place of `tools/securom.py`'s rules if it gives the same.

**Done:**
- `tools/securom.py` re-assembles with ML. `masm()` writes capstone's text as MASM (gen-asm.py's spelling, without its
  `*1` and its branch sizes); `plan()` makes the items of a moved function (an instruction, a `jmp` over padding with
  its nops, or a sequence put in as `db`), `masm_function()` gives each a public label and the branches labels or
  externs, and `reassemble()` runs one ML batch for every function and reads the bytes back from the object, the
  externs resolved to the function's address, with each item's offset for `find_sequences()`. A patched function's
  touched instructions are pieces of their own in the same batch. `reencode()`, the branch sizing and
  `branch_bytes()`/`branch_size()` are gone. The table's format is unchanged (only 45c4b0's message now says ML), so
  ci-pr-files.py's validation needed nothing.
- The object is kept in `build/obj/securom/` by the hash of the batch's text (eight kept, and in `GTASA_OBJ_CACHE`
  too), so a build with nothing changed doesn't run ML. A function ML has an error in is taken out and the batch run
  again; it's then refused (none is).
- docs/decompiling.md: the pass's section says how, and a new subsection has the ML 7 / ML 10 / GNU as table.

**Learned:**
- ML 7 and the rules agree byte for byte on everything the pass covers: all 204 dual and equivalent functions before
  sequences and tails (175 SecuROM's as they come, 29 short of it by their sequences and 45c4b0's check), and all 982
  rewritten functions that match as compiled (297 moved, 685 patched) unchanged. There's no function where ML changes
  something the rules didn't, or the other way round, so neither one wins anywhere: both give 203 of 204.
- What ML can't express stays in Python: the padding a short `jmp` skips is nops, as is padding in a patched range
  (assembling the `lea`s with ML instead loses 12 moved functions that matched, 3 more with sequences go wrong, and 3
  of the 11 patched ones); and a patched instruction that gets shorter goes where the crack's `jmp` was, or ends where
  cl's did. So SecuROM's disassembler printed the padding a `jmp` skips as nops (data, to it), and not as `lea`s.
- ML 7 vs ML 10 vs GNU as, on what a disassembler prints for cl's bytes: ML 10 differs only in `cmp r8, r8` (cl's
  `3a`); GNU as keeps cl's base and index and the `test`'s operands, and gives `39` for a 32-bit `cmp`. Only ML 6/7 is
  SecuROM's on all of them.
- The 12 `near@` branches are all forward, over 87 to 127 bytes as cl's code is: they'd fit short in ML's layout
  of cl's code, as they do in the rules'. So they're not ML's sizing; they'd be near in SecuROM's own layout if its
  code between them was longer, as it is where the maker collapsed a sequence (untested: the cracked exe's `.HOODLUM`
  copy would show it).
- ML's batch of the 203 is about a second cold; the build took 2m11s with its object cleared first (2m09s before
  #3157, same machine).
- Gates: build.py matches both exes, `build/gta_sa_original.exe` `23343eaae1b8ec10...`, try-func.py --all 0 failed,
  the non-matching link builds, report.py --summary unchanged.

**Decided:**
- The rules are dropped, not kept beside ML: they gave the same bytes for every function, and ML is what SecuROM ran.
- Absolute operands are written as numbers, not symbols with relocations: the 32-bit encodings ML picks for them
  don't depend on that, and only the branches out of a function need resolving.

**Next:** whether the `near@` branches and the tails follow from SecuROM's longer code before the maker collapsed its
sequences, which `.HOODLUM` would show.
