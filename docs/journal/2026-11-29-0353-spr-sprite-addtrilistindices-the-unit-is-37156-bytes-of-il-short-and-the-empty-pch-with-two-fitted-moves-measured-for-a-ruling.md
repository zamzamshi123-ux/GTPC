# 2026-11-29: #3751 (spr) Sprite.obj's AddTrilistIndices: the unit is 37,156 bytes of IL short, and the empty `.pch` with two fitted moves measured for a ruling

**Asked (maintainer, 2026-11-29):** Sprite.obj has ~5.3 KB of LINK 7's image from one copy out of place: the original
writes sprite2d.h's CSprite2d::AddTrilistIndices (70cde0) at the unit's head, ours writes it at the end of pass 1. wp1
ruled out every place of sprite2d.h in precompiled.h. Find what on Sprite.cpp's side gives the original's order; land
it if backed, bring numbers if it needs EMPTY_PCH_UNITS or an invented form.

**Answer:** no backed text of Sprite.cpp gives it, so nothing in src/ or tools/ changes and this entry is docs only.
- **The cause** is the `.pch` offset rule
  ([11-25-1428](../symptoms/2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
  read from the copy's side: a precompiled body's copy comes out right ahead of the first function whose `ex` offset
  in the unit is past the body's offset in the `.pch`. AddTrilistIndices is at **0xcce9** in the `.pch` (sprite2d.h
  comes in through loadingscreen.h, the list's last header). Sprite.cpp's own functions run from Initialise at
  **0x3bc5** to the second Set4Vertices2D at 0xccaf, so the copy comes out after that one, at the end of pass 1.
- In the original it is right after GetViewMatrix (Camera.h, parsed in the unit, `ex` 0x3454) and ahead of
  Initialise. So the original's unit had its own IL past the copy's offset before its first function: on our `.pch`,
  **37,156 bytes (0x9124) more own IL between GetViewMatrix's body and Initialise** than ours.
- A black box proves it. A scratch header of N one-line inlines, read right after Camera.h, puts AddTrilistIndices
  after GetViewMatrix and ahead of Initialise once Initialise's `ex` passes 0xcce9: N = 236 gives 0xc96b (copy after
  CalcScreenCoors), N = 420 gives 0x13bb3 (copy at the head). With it, **the whole unit comes out in the original's
  order**: CalcHorizonCoors and the Buffered functions are still held as the original has them, because those holds
  don't come from AddTrilistIndices. CalcHorizonCoors waits on GetPosition, held on CMatrix::GetTranslate (`.pch`
  0x4ce8). That form is an invented include chosen for its IL, so it isn't offered.
- Nothing backed brings that much IL. Android's Sprite.cpp reads nothing our unit doesn't: bacamera.h and baimmedi.h
  are declarations only. libGTASA's line table for the unit (stmt_list 0x45818c) lists, besides RenderWare's and the
  mobile driver's, only headers that our unit already reads: Sprite.h, sprite2d.h, Rect.h, Vector2D.h, Vector.h,
  matrix.h, quaternion.h, color.h, draw.h, Placeable.h, dma.h and Maths.h. Sprite.obj's data
  (config/data/Game/Renderer/Sprite.csv) has only Camera.h's dynamically initialised constants, so no other header
  with such constants was read. This is the same shortfall pchm's 17 units showed (0.2
  to 42 KB): the original's headers held bodies that ours don't.

## The empty `.pch` for Sprite.cpp, for the ruling

Under EMPTY_PCH_UNITS, sprite2d.h's body is the unit's own IL. Alone, that gives what wp1 measured: AddTrilistIndices
in, but GetViewMatrix out (sprite2d.h is read at Sprite.cpp:3, ahead of Camera.h at :4), and CalcHorizonCoors in pass 1,
because nothing in the `.pch` holds it. Two further moves give the original's order:

- **R1a:** Sprite.cpp on EMPTY_PCH_UNITS, Camera.h included ahead of sprite2d.h, and CalcHorizonCoors defined last,
  after the second Set4Vertices2D. Every function is in the original's order.
- **R1d:** the same, but with Android's include order kept. GetViewMatrix's 16-byte copy is then the one out of place:
  AddTrilistIndices comes out at 70cdd0 and GetViewMatrix at 70cde0.

Both moves go against the evidence:
- Android's Sprite.cpp includes sprite2d.h ahead of Camera.h;
- libGTASA's DWARF has CalcHorizonCoors at Sprite.cpp:208, right after CalcScreenCoors (:153) and long before the
  Set4Vertices2D pair (:1920, :1988).

Under the main `.pch`, the 37 KB of missing IL accounts for the original's order with Android's include order and
libGTASA's definition order both as they are. The rulings allow a definition order or an include fitted to the
original's layout, with a comment. But here both moves are needed only because the `.pch` is the empty one, so they
stand or fall with it.

Measured on main 57c29bc18 (full build, seq2, `link7.py --compare`, `build.py --link-only --link7` and imgattr.py,
cpo5's bssdump.py on all 473 objects):

| | copies out of order (seq2) | own | `.text` in place | LINK 7 image, bytes differ (patched) | `.bss` | build |
|-|-|-|-|-|-|-|
| main 57c29bc18 | 200 | 9 | 0x41d917 (98.74%) | 63,687 (62,150) | | matches |
| R1a | **199** | 9 | 0x41eea5 (98.87%) | **58,307 (56,770)** | 0 of 473 objects differ | matches |
| R1d | 200 | 9 | 0x41ee73 (98.87%) | 58,366 (56,829) | 0 of 473 objects differ | matches |

- **Where R1a's 5,380 bytes come from:** Sprite's 5,190 bytes from shifted functions and its 81 bytes of references,
  plus 109 outside every object's `.text`. No other object's count moves. R1d leaves 50 of Sprite's bytes, for the
  swapped 16- and 48-byte pair; Initialise is at 70ce10 under both.
- **Bytes:** `try-func.py src/Game/Renderer/Sprite.cpp` gives 0 failed under R1a.
- **Counts:** Sprite.cpp has no count-fragile function, and the change reaches no other unit, so no count window
  moves.
- **Gates on R1a** (the tree with R1a and the ide/ files regenerated): build.py `matches`, the original's sha256
  starts 23343eaae1b8ec10, the patched exe equals config/gta_sa_patched.sha256, `try-func.py --all` 0 failed,
  `--nonmatching --link-only` built, check-relocation only the usual _TEXT_HA and .rsrc values, and `link7.py
  --nonmatching --check`, `gen-ide.py --check` and check-build-tools all exit 0.

## What a landing would be

- tools/build.py: `"src/Game/Renderer/Sprite.cpp"` on EMPTY_PCH_UNITS with its line (copies 1 to 0 with the two
  moves), and `gen-ide.py`'s ide/ files regenerated.
- src/Game/Renderer/Sprite.cpp: `#include "../Core/Camera.h"` ahead of `#include "sprite2d.h"` (R1a only), and
  CalcHorizonCoors moved after the second Set4Vertices2D, each with a comment giving 70cdd0/70cde0 and 70e3e0.

The variants are backed up in ~/.cache/gtasa-maintainer/spr/: r1a.patch (build.py, Sprite.cpp and ide/), v3.cpp
(R1a), v4.cpp (R1d), exp.py (a variant's emission order), exrecs.py (its `ex` records) and the measure logs.

## Next

- The ruling: R1a, R1d, or neither. With neither, Sprite's 5,190 bytes wait on the headers' missing bodies, the same
  question as pchm's units.
