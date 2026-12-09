# 2026-11-13: jd1, the game's drafts re-measured under `/J`, and `_rwD3D9NativeTextureRead` drafted

**Done:** ran `try-func.py SRC ADDR --symbol S --flags /DNONMATCHING` on every game draft (`nonmatching` rows under
config/matched/Game, Camera.cpp's left out as it's held), 219 functions, on main after #2091 and #2092, and compared the
bytes that differ in each function's body with md1's run of the same command before `/J` (its gaps.tsv, 2026-11-12).

| Outcome under `/J` | Count | Functions |
|---|---|---|
| Matches now | 1 | `CWaterLevel::CalculateWavesForCoordinate` (6e6ef0): 4 before, matches now, but uj1 found it matches with or without `/J`, and its draft comment says why it stays one (in the file it changes its caller's frame) |
| Closer | 1 | `CEventDamage::ComputeDamageAnim` (4b3fc0, Events.cpp): 1452 -> 857 |
| Further | 0 | |
| The same number of bytes | 217 | all the others |
| Failed to compile | 0 | |

Neither change can be put down to `/J`: 6e6ef0 matched alone without it, and Events.cpp changed on main between the two
runs (#2075 and #2082 added inline copies to it), and it's zyqvolt's (#36), so it wasn't looked at further. So `/J`
moved no draft, closer or further, as far as byte counts show. That fits what it does: it only changes code where a plain `char` is widened
(`movsx` against `movzx`) or compared, and only XUTILITY's 10 symbols (docs/symptoms/2026-11-12-2326) are added, in files
that read a C++ library header.

No draft's source has a char-signedness workaround left. The `(UInt8)`, `(uint8)` and `(RwUInt8)` casts in draft files
are float-to-byte conversions (colours, alphas, speeds), `Int8` and `int8` are Android's `signed char` typedefs
(src/Game/Core/dma.h, as Android's), and replay.cpp's `(int8)pPacket[2]` reads a signed byte heading. uj1 already
dropped the workarounds from the 28 matched functions that had them.

Nothing was matched in part 1: the one function that matches alone (6e6ef0) is WaterLevel.cpp's, #287 (zyqvolt's).

**Part 2, 4cd820:** claimed on #93 and written in src/Game/RwStuff/d3d9texdic.c from its asm, with rwcore.lib's
d3d9texdic.obj (VC6) as a byte reference (extracted from deps/rw36's rwcore.lib by its member name, as `ar` doesn't
read the MS long-name member). Here's how the game's copy differs from rwcore.lib's: a compressed texture that isn't a
cube is made with `gtaD3D9CreateTexture` (730510), not `IDirect3DDevice9_CreateTexture`, and the U and V addressing modes are
`RwTextureSetAddressingU(texture, x >> 8)` and `V(x >> 12)` with no `& 0x0F` (`sar`/`shl` and no `and`). Everything else
is the SDK's structure, as the asm has it. It's a draft (1280 bytes differ, 4 bytes long):
from the palette reads to the end it's the original's code except for one stream reload and the loops' alignment. Before that the
registers differ. The original keeps the stream in ebp, except in the compressed branch, where ebp has the D3D format and the
stream is reloaded at the branch's end, and the level count is in ebx. rwcore.lib's object does the same, so it comes from the
source, not the compiler. The logging compiler shows one colouring pass with the stream's first range ending after the first
reads. What was tried is in the draft's comment.

**Learned:** byte counts are a coarse measure, but 217 identical counts out of 219 show `/J` doesn't reach the drafts. A
draft whose gap moved after a flag change should be checked against what else changed in its file first.

**Next:** 4cd820's register puzzle: why the original's stream range goes round the compressed branch (a split C2 makes
under pressure, or something in the source that ends the range there).
