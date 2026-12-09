# 2026-11-27: #3750 (f21) text.cpp's four twins named in cl's emission order

**Asked:** census link7's 21 own functions out of place and land what an allowed change places (maintainer's goal for
2026-11-27: LINK 7.0 as the IDE's Matching link, #3736).

**Answer:** text.cpp goes from 2 to 0, so `link7.py --compare` gives **19 of 11736** (13 objects) on its own, with the
same bytes. It's a change to config/matched/Game/Text/text.csv only: four rows swap their symbols. cen2, l7r and doc59
listed it as a decision for the maintainer (inc's finding), so this pull request is that decision, ready to take or
close.

## The four functions

69f510, 69f640, 69ffa0 and 69ffd0 are 0x30 bytes each and byte for byte the same (`if (pBuffer) { delete[] pBuffer;
pBuffer = NULL; } Count = 0;`). Nothing in the exe refers to any of them: no absolute pointer in the file and no
`call`/`jmp` rel32 to them in `.text` (every caller has Unload inlined, /O2 being /Ob2). So the bytes can't say which is
which; only where cl emits each does.

| address | config's name (before) | after | where cl 13 emits it |
|-|-|-|-|
| 69f510 | `??1CKeyArray` | `?Unload@CKeyArray` | its definition, text.cpp:66, after CKeyArray::Load, pass 1 |
| 69f640 | `??1CData` | `?Unload@CData` | its definition, text.cpp:153, after CData::Load, pass 1 |
| 69ffa0 | `?Unload@CData` | `??1CKeyArray` | the in-class destructor's copy (text.h:26) inlines the later Unload, so it waits (R2); out after CText::Unload |
| 69ffd0 | `?Unload@CKeyArray` | `??1CData` | the same for text.h:45, after ~CKeyArray's copy, in header order |

The old names put each Unload where its definition can't come out (in place, after CText::Unload) and each destructor
copy at the head of the file, where cl doesn't emit it. With the new ones every function of text.obj is in the
original's order. The functions.csv and labels rows keep IDA's names (`ZN5CData6UnloadEv` at 69ffa0 and so on), which
came from matching byte-identical functions and say nothing about which twin is which.

**Measured:** build.py `matches` (23343eaae1b8ec10); `link7.py --compare` 21 → 19 own functions out of place, 14 → 13
objects; `.text` bytes in place unchanged (89.83%), as the four are the same bytes. Gates: see the pull request.
