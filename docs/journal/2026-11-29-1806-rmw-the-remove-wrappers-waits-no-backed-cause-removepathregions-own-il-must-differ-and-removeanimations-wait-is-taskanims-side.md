# 2026-11-29: #3750 (rmw) the Remove wrappers' waits: no backed cause; RemovePathRegion's own IL must have differed, and RemoveAnimations' wait is TaskAnims-side

**Asked (maintainer, 2026-11-29):** find what text made the original's CStreaming::RemovePathRegion (pathfind.obj,
44e4c0) and RemoveAnimations (TaskAnims.obj, through `~CTaskComplexPlayHandSignalAnim` at 61bdf0) wait a pass, while
RemoveIpl (404510) and RemoveCollisionModels (410360) don't (own4's journal 2026-11-29-0500, pth3 #3750
7249561002, stw #3751 7251592795). Land it if backed.

**Answer:** no backed cause. Nothing lands in src/. Under every rule cl 13 shows, the only text that can make a
precompiled wrapper wait is the wrapper's own IL, and in the original the two cases have different causes: pathfind's
needs a reference in RemovePathRegion's own body that the code doesn't show, and TaskAnims' is in TaskAnims' own text.
Measured on main 243b43836: seq2 moved copies 182, own 4, LINK 7 image 38,141 bytes differ (36,595 patched); pathfind
is the biggest object share (imgattr 4,919), TaskAnims next (3,345).

## What I measured

Black boxes are real cl 13 (`/O2 /Gy /GX /MT /J`, a `/Yc` + `/Yu` `.pch` holding pth3's `S` wrapper class, 30 own
filler functions so the unit's IL is past the wrappers' keys). Kit: scratch `rmw/kit/bb.py`, `gen.py`; specs s1-s5,
backed up in ~/.cache/gtasa-maintainer/rmw/.

- **Unit-side text never holds the wrapper `RemR(i) { RemM(i + 25511); }`** (base: `ReqR RemR f0 Sh f1 Up f2`):
  - taking `&S::RemM` in a later function, a later direct call `S::RemM(g)`, a template caller instantiated at the
    end, a global with a dynamic initializer calling RemR, a static local initialised by a RemM call, a friend
    declaration of RemM: no change;
  - a free, `static`, namespace or other class's function named `RemM` with a body: no change (the F rule is per
    symbol, not per name);
  - a later `S::ReqM` body: ReqR waits, RemR doesn't;
  - `inline void S::RemM(int);` at namespace scope is error C2761, so a unit can't redeclare it.
- **A body of the callee holds it, wherever it's parsed.** A non-inline `void S::RemM(int) { ... }` in the
  precompiled header itself is written again in every `/Yu` object and holds RemR as a unit body does (pth3's u3). In
  the game that would be two definitions of CStreaming::RemoveModel (LNK2005); the exe has one (4089a0, streaming.obj).
- **A reference inside the wrapper holds it** (s5): `if (0) RemS(i);` to a later in-class wrapper gives
  `ReqR RemS f0 f1 f2 RemR Sh Up`, with RemS's copy written at its key.
- **RemoveAnimations can't wait in AnimManager.** With pth3's probe (a RemoveModel body at the end of a scratch copy of
  AnimManager.cpp), RemoveAnimations comes out after `LoadAnimFile(RwStream *, ...)` and Shutdown after it, own 0 → 2.
  The original has Shutdown at 4d4130, as main does. So stw's finding (P1b) holds for an F wait too: TaskAnims' hold is
  TaskAnims-side, and own4's option A is the right shape.
- **The exe:** the copies 404510, 410360, 44d060, 44e4c0, 40c180, 40c1a0, 40c1c0, 407100 and 407120 have the same
  shape (`mov r, [esp+4]; add r, base; mov [esp+4], r; jmp`). Only 40c180 (from 40e285 and 584bdd) and 40c1c0 (from
  4766eb) are called out of line, so the rest are copies cl writes for every referenced inline. Nothing returns
  `0x63a7`/`0x63e7` or `index + 0x63a7`, so no helper (stw).

## Why that leaves no backed form for pathfind

- cl 13 decides the order with the whole unit's IL (pth3's u2: RemR is at its key though both callers are compiled
  later), so a body waits only by P, F or S on what its own IL refers to.
- RemovePathRegion's text refers only to RemoveModel, and RemoveModel can't have a body in pathfind's compile (above).
- So the original's RemovePathRegion, as compiled in pathfind, referred to something with a later body that the code
  doesn't show: a reference in a dead or folded statement. It leaves no inlined record in libGTASA's DWARF, and no
  copy in the exe if its target has a copy anyway. pathfind is RemovePathRegion's only user (stw), so such a reference
  in Streaming.h contradicts no other unit. pathfind.cpp has the same kind of trace elsewhere: CheckGrid's original
  hold came from debug code that compiled to nothing (#4216).
- Nothing in Android, the DWARF or the exe says what that statement was, so any form is invented (#4349's class).

## The invented form, measured for a ruling

A dead reference to a later in-class wrapper whose copy streaming.obj keeps anyway (RemoveScript, 40c1c0), at the top
of RemovePathRegion's body (Streaming.h:222), with #4216's Shutdown block removed (pathfind.cpp:2300). Both
`if (0) RemoveScript(index);` and `(void)&RemoveScript;` give the same objects:

| | main 243b43836 | form |
|-|-|-|
| moved copies (seq2) | 182 | 181 |
| own out of place | 4 | 4 |
| LINK 7 image, bytes differ (patched) | 38,141 (36,595) | 32,992 (31,569), −5,149 |
| `.bss` (bssdump) | | 0 of 473 objects differ |

Shutdown comes out at the original's 450950 without its dead block. But it costs AEPoliceScanner's PlayLoadedDialogue
(4e6f60, 0 room upward): `build.py` stops at 8 bytes there, for all three spellings tried (`if (0) RemoveScript(index);` on its own lines, `(void)&RemoveScript;` on its own lines,
and on the wrapper's one line), so it's the reference in the `.pch`, not the line numbers. The image and `.bss`
figures above are from the build's objects with 4e6f60's 8 bytes off, so they hold once 4e6f60 is paid for.

## Next

- TaskAnims: own4's option A (accepted, landing under own4).
- pathfind: the form above needs a ruling (FAKEMATCH, a cleanup issue) and a count payment for 4e6f60.
