# A result set in the arm that can't fail, tested once after both, puts the failing return last

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a `switch` whose cases return FALSE on a failed call. The original has one `return FALSE` block as the
function's very last block, after the `return TRUE` epilogue, and in one case the else arms of two nested `if`s (the
ones that make no call) are laid out far below, after an unrelated `jmp` in the middle of the case; ours has the
failing epilogue in line after the first failing test of that case and the else arms in place. Same instructions, 461
bytes. `_rwD3D9RasterLock` (4c9f90): the block-layout log has `pull L83678@511 after jmp@440`, the `default:`'s
`return FALSE` (which every other copy was sunk into) pulled up to the first `if (FAILED(hr)) return FALSE;` that is
followed by a jump over `else` arms.

**Try:** take the test out of the arm: give the arms that can't fail the result (`else { ...; hr = D3D_OK; }`) and
test once after the whole `if`/`else` (`if (FAILED(hr)) return FALSE;`). cl threads the arms that set it past the
test, the failing jump is a plain `jl` to the shared block at the end, and the layout pass then pulls the rest of the
case up instead, which leaves the else arms where the original has them. 4c9f90 matched with that alone.
`_rwD3D9RasterUnlock` had the same `hr = D3D_OK` in its draft already.

The other way round in `_rwD3D9RasterUnlock` (4ca290): the original pushed `ebp` ahead of the `switch` though only
one case uses it, and ours pushed it inside that case. Its arms ended in `return TRUE;` with the flags cleared after
the `switch` for the rest; with each `if` given an `else` that clears the flags, a `break`, and `return TRUE;` after
the `switch`, every path that uses `ebp` runs on to the common return, and the push moves up to the `switch`.
