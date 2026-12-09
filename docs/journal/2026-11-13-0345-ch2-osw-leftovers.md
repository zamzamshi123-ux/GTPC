# 2026-11-13: ch2, what was left of osw.cpp (#335)

**Done:** went through the chunk's four drafts and the functions with no row.

| Address | What it is | Before | After |
|---|---|---|---|
| 7486a0 | `InitApplication` | draft, 37 bytes off | **matching**: the icon is loaded ahead of the stores |
| 748710 | `WinMain` | draft, 1147 bytes off (0x834 against 0x810) | draft, 5 bytes off: one `mov ecx, eax` / `add esp, 4` pair the other way round |
| 747eb0 | `MainWndProc` | draft, 300 bytes off (0x71d against 0x710) | draft, 150 bytes off, the original's size: the DVD loop is a `while (true)` with two breaks |
| 745920 | `Resolutions` | draft, 222 bytes off | unchanged; the forms of the flag test tried are in its comment |
| 744d50, 744d90 | `CPad::GetAltJustDown`, `CPad::GetTabJustDown` (were `isMenuKeyJustPressed`, `IsTabJustPressed`, `int32`, in Pad.cpp) | matching | matching, as osw.cpp's copies of Pad.h inlines returning `bool`, with Android's names |
| 849150-8491f0 | Camera.h's and handlingMgr.h's six constants, ColModel.cpp's | asm | **matching** |
| 747130, 747140, 747150 | `(x >> 24) & 1`, `(int8)p[2] & 0xFF`, `*p & 0xDFFFFFFF` | asm | asm: no caller and no name (nn1's entry, 2026-11-12-2252) |
| 7467d0, 746800 | SecuROM's marker code | asm | asm: 746800 stores its own labels' addresses and calls `GetCurrentThread` with magic values in eax and ecx between pushes and pops of the registers, which is inline asm (lo1's entry, 2026-11-12-2155); 7467d0 is the checksum loop it calls |

**Learned:**

- A static function's register argument arrives where the callee keeps it, and the caller's registers follow
  (symptom 2026-11-13-0345). `WinMain`'s whole register rotation came from `InitApplication`.
- `a || b` ahead of a `return FALSE` shares the later returns' epilogue; two ifs give the first its own and sink the
  pushes (symptom 2026-11-13-0345).
- `WinMain`'s frame was 0x10 bigger for `rect` at function scope: in its own block it shares the slot of
  `GetMouseSetUp`'s result (as docs/symptoms/2026-11-09-0710).
- `WinMain` tests the Alt and Tab helpers' results with `test al, al`, and they sit right after protCheck.cpp's last
  function and ahead of osw.cpp's first copy (`CLoadingScreen::IsActive`, 744db0), with no other caller: they're
  Pad.h's inlines, as Android's `GetAltJustDown`/`GetTabJustDown` are, emitted by osw.cpp.
- The six initialisers at 849150-8491f0 are between streaming.cpp's and ColStore.cpp's, and write 96553c-965550, just
  ahead of ColStore.cpp's `.bss`. Of the files between them (ColBox, ColLine, ColModel, ColSphere and Vector.cpp), ColModel.cpp is the
  one with Pools.h and Collision.h, so it has them: it includes Camera.h and handlingMgr.h itself now.

**Decided:** `HICON icon = LoadIconA(...)` in `InitApplication` has no FAKEMATCH tag: the asm calls `LoadIconA` before
any member is stored and stores `hIcon` in member order, which is a value worked out ahead of the structure, and the
natural single statement in either place gives other code. It's said in the pull request for the maintainer to judge.

**Next:** `WinMain`'s last 5 bytes (its comment lists what was tried: the copy of `GetPad(0)`'s result has to come ahead
of the argument pop in the block for `NewState.CheckForInput()` alone). `MainWndProc`'s registers: every load of
`window` and `wParam` skips eax in the original. `Resolutions`' `and ecx, 1 / test cl, cl`. `functions.csv`: 744d50 and
744d90 are osw.cpp's, 849150-8491f0 ColModel.cpp's.
