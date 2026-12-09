# Swap only a code-less test's class to find which pass it steers

Family: tools

**Symptom:** a tagged always-true test or dead flag block (FAKEMATCH, no code) has to be paid off, and the issue's
history lists forms tried without saying what the test does for the compiler: the inline verdict, the locals' numbers,
the late temporaries or the block layout. Each mechanism has different readable candidates, so a form sweep without
knowing which one is blind.

**Try:** change the test's spelling class and nothing else, then run try-func on the whole file. The classes reach
different passes
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)):

- `bool d = false; if (d) {...}` to `if (0) {...}`: still matches means a locals-numbering lever (any class numbers
  the reads); stops matching means late temporaries (only class V reaches value numbering).
- `bool t = true; if (t)` to `if (1)`: still matches means an inliner-only lever; stops matching means layout (only
  class V or T survives the relink).
- `if (1)` to `bool b = true; if (b)`: an inliner-only lever may still match, or the layout may move with it.
- the test removed: the baseline, which should differ.

cfa made 12 predictions this way on six tagged functions (whole-file try-func, origin/main d042e0c29), and all 12
held:

| Site | Mechanism | Swap | Predicted | Measured |
|---|---|---|---|---|
| #3175 GenerateRoadBlocks 4629e0 | layout | bTrue to `if (1)` | differs | 1127 bytes from +5c, 0x952 (= no test) |
| | | bTrue to `if (true)` | differs | the same 1127 bytes |
| | | bTrue to `Int32 nOne = 1; if (nOne)` | matches | 0 failed |
| #2820 ProjectileInfo::Update 738b20 | inliner | `if (1)` to `if (true)` | matches | 0 failed |
| | | `if (1)` to `bool b = true; if (b)` | may move | 2479 bytes from +f, 0xd28 (layout moved) |
| | | `if (1)` removed | differs | 2659 bytes, 0xd43 |
| #2303 PositionPedOutOfCollision 5e0820 | inliner | `bUseNodes && !IsEmpty()` to `if (1) if (1)` | matches | 0 failed |
| | | tests removed | differs | 305 bytes from +1b (+3 functions) |
| #2739 CRope::Update 557530 | locals numbering | `bool bDebug = false; if (bDebug)` to `if (0)` | matches | 0 failed |
| | | block removed | differs | 15 bytes from +8b1 |
| #2748 ProcessLookAroundCam 45d760 | locals numbering | `bool bDebug = false; if (bDebug)` to `if (0)` | matches | 0 failed |
| | | block removed | differs | 572 bytes from +f |
| #2740 UpdateVirtualChannels 4e0450 | late temporaries | `bool bDebug = false; if (bDebug)` to `if (0)` | differs | 15 bytes from +5b (= no block) |

The swapped spellings are probes, not payments: an `if (0)` block is dead code too. What the swap tells you is which
readable thing to look for, and which to stop looking for: a branch that dominates the site, an earlier direct read,
enough value-numbered nodes to cross a wrap (721 at #2740), or an edge walked first. cfa's `vv.py` runs one variant
through try-func and restores the file (`~/.cache/gtasa-pc/fm/cfa/kit/`, variants in `fm/cfa/v/`, runs in
`fm/cfa/runs/`).
