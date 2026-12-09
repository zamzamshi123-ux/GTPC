# 2026-11-10: Dual functions are linked from src/, by way of a patch

**Done.** The maintainer decided that a dual function's compiled code, not its asm, is what the build places, and that the
build is then held to the compact exe with a patch applied. `tools/make-patch.py` makes `config/dual-patch.csv` (one row
per dual function: its slot and its funclets' as our build fills them, or why it was refused) and
`config/gta_sa_patched.sha256`. `build.py` links twice: `build/gta_sa.exe` with the patched dual functions from `src/`,
held to the patched sha256, and `build/gta_sa_original.exe` with them from asm, held to the compact exe's.
`--original` links only the second. `try-func.py` reads the second, so it compares dual functions against SecuROM's
bytes as before, and `--dual` runs `make-patch.py` after recording.

Of the 167 dual functions, 166 are patched in. The one refused is `CStuntJumpManager::Init` (49ca50): cl's code is 96
bytes and its slot 95, as SecuROM's encoding of it is a byte shorter. The patched exe's sha256 is
`f2856299b411bf0383012773c3fa6be5907671fdf8fd17f63c918de3ea5c7cf7`, and it differs from the compact exe in 11072 bytes,
all inside the dual functions' slots. Nothing refers to the inside of a dual function's slot but its own code. The only
references inside a funclets' slot from elsewhere are the exception table's to the later funclets of
`CCarAI::TellOccupantsToLeaveCar` (41c760) and `CRunningScript::ScriptTaskPickUpObject` (46af50), whose funclets are
the original's bytes, so they stay right.

**Learned.** The reference scan resolves each relocation of the link by itself, from the map's input sections and the
script's assignments; all 213931 of them agree with the bytes ld wrote. Four dual rows had `00` as their fill, which
`try-func.py` took from the original's code at the point ours ends; the patch pads with the original's padding instead
(`90`). Most of `build.py`'s time was every object reading all of `config/aliases/` again: read once per link, the two
links take 32 seconds where one took 75.

**Decided.** The asm of a dual function stays in `asm/`, as the compact exe build needs it and `try-func.py` compares
against that build. The patch's file is the switch: a dual function is linked from `src/` when its row has bytes, and
`build.py` fails while a dual function has no row, so the patch can't silently lag behind `config/matched/`.
`ci-pr-files.py` takes the two files from a pull request too, checked as hex and numbers.

**Next.** Two pull requests that each add a dual function conflict in `config/gta_sa_patched.sha256`; the merge needs
`make-patch.py`, which needs the compact exe, so it's the maintainer's.
