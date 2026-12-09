# 2026-11-16: GetMovieMedia matches with every error through one bail: return (m49)

**Done** (#127):

- `GetMovieMedia` (4e7990) matches. It was 1 masked / 3 bytes off: `mov ax, 0F827h` where the original has `mov eax,
  0FFFFF827h`. The fix is the error-handling shape: each failure is `goto bail;`, the missing track is `err =
  invalidTrack; goto bail;`, and the function ends `bail: return err;`. Tagged FAKEMATCH #2827: QuickTime is PC only,
  libGTASA has nothing for it, and only the bytes back the gotos. VC10 compiles this text to Steam's 4f2c60 byte for
  byte, as it did the old direct returns (steamdr), so Steam doesn't choose.

**Learned** (the new symptom file):
- The movzx and sweep10 notes were right that invalidTrack must be a variable sharing a return. The missing piece was
  which edges share it. With all four failures on one return, cl splits the return per edge before colouring. Each def
  gets its own web, and the last path's copy is the 16-bit `mov ax, si`.
- The saveplace hooks (ida/saveplace/kit/hk.py, with `W=<worktree>`) show why the partial forms failed:
  - with nested `if (err == noErr)` blocks, the else-join blocks sit between the restore points and the exit;
  - with a `bail` the success path doesn't reach, the invalidTrack restore leads to `bail`, not the exit;
  - with two of the failures on `bail`, the two edge blocks sit right before the exit.
  In each case esi's save climbs to the entry. With one or no early failure on `bail`, there's no split, and the copy is
  `mov eax, esi`.
- The hooked C2 was restored afterwards (hash checked).

Scratch variants and logs: `.wt/m49/build/m49/` (fv.py runs a body variant through try-func, lcv.py logging-compiles one).
