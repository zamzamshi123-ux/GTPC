# 2026-11-14: solo77, osw.cpp's Resolutions and MainWndProc

**Done:** took the two osw.cpp drafts that came out of the 12-hour window (#335). `MainWndProc` (747eb0) went from 150
bytes off to 2: all of its register differences were one step of the scratch-register rotation, starting at
WM_SIZING's reload of `window`, and an aggregate local for the width and height (RwRect, height first) fixes that case
and every one after it. What's left is one jump table entry (0x20a goes to LBUTTONUP's epilogue copy, the original's
to WM_CLOSE's). `Resolutions` (745920) is unchanged at 222 bytes; its comment has the 50 forms tried.

**Learned:** the rotation can be set off by how a value is held, not only by statements: plain int locals and a
struct's members differ (symptom 2026-11-14-1705). The empty `case WM_TIMER: case 0x20a: return 0;` is always merged
into the latest `return 0` in the epilogue's jump list, wherever the case is written. For 745920: the binary's code
has `and r32, 1` / `test r8, r8` nowhere else in the game; cl 13 only keeps the dword load and the `and` when the
masked int has a second use, and every such use leaves code of its own.

**Decided:** RwRect for WM_SIZING, as WM_SIZE has one, with the comment saying any aggregate does. No FAKEMATCH tag, as
it's a draft.

**Next:** 747eb0's table entry needs a form whose WM_CLOSE `return 0` jump comes ahead of LBUTTONUP's in the jump list.
