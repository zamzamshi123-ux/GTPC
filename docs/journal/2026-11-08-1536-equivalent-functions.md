# 2026-11-08: equivalent functions, for what the crack reassembled

**Done**
- `tools/find-rewritten.py` writes `config/rewritten.csv` from our base and the cracked exe: 500 moved functions (their
  first instruction a `jmp` into `.HOODLUM`) and 707 patched ones, with the byte ranges that differ. Those are the
  counts the tools table of decompiling.md already gives.
- `try-func.py --equivalent` records a function in that list as `equivalent` when it's cl's but for how the crack
  encoded it. The comparison decodes both with capstone, which already reads `38 D8` and `3A C3` the same, and so the
  imm8 and imm32 forms of a `push`. Then:
  - Rewritten instructions only have to agree in mnemonic, prefixes, operands and sizes. The two registers of a
    `[base + index]` can be either way round. A branch has to go to the same instruction, wherever that is now.
  - Padding doesn't count: nops, `lea r, [r]`, `shr r, 0`, `mov r, r` and a `jmp` over only those. A relocated
    instruction isn't padding, though: cl's `lea eax, [eax + 0]` is a placeholder for a displacement the linker fills in.
  - Anything the crack didn't touch is held to the bytes, and what's left of the original after cl's last `ret` has to
    be in rewritten bytes, with nothing jumping into it.
  - Relocations are followed as `--accept` follows them. References to the function's own switch tables are compared
    entry by entry, as which instruction each goes to.
  - `--all` compares equivalent rows again. The build links their asm, so nothing about the exe changes.
- `report.py` counts an equivalent function as matched but not complete (objdiff's `matched_code` and `complete_code`).
- `CdStreamGetStatus` (4063e0) is the first one recorded: a long `push 1` was its only difference.

**Learned**
- The retail 1.0 US exe can't give the original bytes back: its whole `.text` is encrypted by SecuROM, with no 4 KB page
  the same as ours. Our base is the cracked exe's `.HOODLUM` copies moved back, which differ from those copies only in
  `call` displacements. So the forms come from the crack's reassembly and nothing earlier is on disk.
- Measured over `config/matched/` at c2182bea0 (the script isn't in the repo):

  | Functions | Pass | Fail |
  |---|---|---|
  | matching, in rewritten functions | all 592, jump tables too | none |
  | drafts in rewritten functions | 125 | 58: all but one a real instruction difference, the other a reference |
  | drafts the crack didn't touch, compared as if moved | 17 | 663 |

  The last row is why it's limited to rewritten bytes. The same forms come out of cl when the source does it: a base and
  index swap follows the order two locals are defined in (see the `order` symptoms).

**Decided**
- The equivalent status is kept apart from matching, and the asm is still what's linked. That way the exe is the same
  bytes whatever this check says, and Almamu can count or drop the status as he sees fit.
- The list is in `config/`, as the cracked exe isn't something everyone has, and `--all` needs the list to check the
  equivalent rows.

**Next**
- Record the other 124 drafts as equivalent, file by file: each comes out of its `#ifdef`. This is best done by the
  chunk's owner, or after its open pull requests land, as most of those files are in open pull requests.
