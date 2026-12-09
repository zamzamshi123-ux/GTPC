# 2026-11-16: PedAttractor.cpp's 5eccb0 is two functions, both matched (dec3)

**Done:** `config/functions.csv` had one 0xe0-byte row, `sub_5eccb0`, for two functions: after the `int 3` and five
`nop`s at 5ecd2b comes a second one at 5ecd30. The row, its asm file and `config/link.txt` are split there:

- 5eccb0 (0x80) is `std::vector<CPedAttractor *>::_Xlen`, the same 0x80 bytes as the four `_Xlen`s before it, with its
  unwind funclet and handler at 83db40. The alias row for it already named `sub_5eccb0`.
- 5ecd30 (0x60) is `std::vector<CPed *>::_Buy` (its `> 0x3fffffff` test calls 5ecab0, `vector<CPed *>::_Xlen`), the
  first of the five `_Buy`s, which matched from 5ecd90 on. Nothing in the exe calls it.

PedAttractor.cpp's object already emitted both, unplaced, so no source changed. `--accept` wrote three alias rows that
point the CRT's `__CxxThrowException@8`, `___CxxFrameHandler` and `exception`'s copy constructor at addresses inside
library code (`__pow_default + 3033` and so on); the four other `_Xlen`s link without them, so they were taken out, and the
build still matches.

**Learned:** the five eh_handler rows after it (83db60-83dba0, the `_Insert_n`s' handlers) and UserTracks.cpp's
83c1e0 and 83c250 (`basic_string::_Copy`'s and `vector<tUserTrackInfo *>::_Insert_n`'s) were never left: each parent is
`matching` with the handler in its funclet columns, the asm files are gone, and `report.py` counts them complete. A list
that tells funclets from functions by `eh_unwind_<parent>_` alone shows a handler-only funclet (`eh_handler_<parent>`,
16 bytes, a parent with no unwind action of its own) as left.

