# 2026-11-12: nn1, the leftovers with no name or evidence

**Done:** went through lo1's leftovers (docs/journal/2026-11-12-2155) with callers, link order, Android's source and
IDA names, the VC7 CRT's objects and headers. None has a caller in the asm, the IDA xrefs or `config/aliases`, so each is
a copy cl emitted for an inline its file uses (or that its header defines), kept because it came first. Five matched (see
the table). The 49caaf boundary is a pull request of its own (docs/journal/2026-11-12-2219).

| Address | What it is | Evidence | Unit | Status |
|---|---|---|---|---|
| 403de0 | `___dummy`, VC7 LOCALE.H's `extern __inline int __dummy() { return _charmax; }` | 8e2b68 is `charmax.obj`'s `.data` (`0xFF`), just ahead of `fpinit.obj`'s `__fltused`/`__ldused`; LOCALE.H defines it only under `_CHAR_UNSIGNED` (`/J`), and it matches with `#include <locale.h>` and `--flags /J` | Building.cpp (the first game object) | asm: needs `/J` for the game (symptom 2026-11-12-2252) |
| 404320 | `return 0x100` | IplStore.cpp's run of copies, between `CRect::DoesIntersect` and `CMaths::Min`; nothing in Android or our source has a 256-returning inline there | IplStore.cpp | no name |
| 404a10 | `CRect()`'s bytes (or `IplDef()`'s) | ColAccel.cpp has both names matched (5b3160, 5b3180); IplStore.cpp's pool allocates raw bytes and nothing constructs an `IplDef` or a `CRect()` there in Android's form | IplStore.cpp | no name decided |
| 4082f0 | `CModelInfo::GetBoundingBox(int)` | Android's `CEntity::GetBoundRadius`, whose copy is streaming.cpp's (4083a0), calls it; with it streaming.cpp also emits `CBaseModelInfo::GetBoundingBox()` and no `GetColModel()` (symptom 2026-11-12-2252) | streaming.cpp | **matching** |
| 406e00 | `CBaseModelInfo::GetBoundingBox()`, not `GetColModel()` | the same; the row's symbol changed, the bytes are the same | streaming.cpp | matching (renamed) |
| 40ef90 | `(float)(int16)x * (1/128)`: decompresses one collision coordinate | PC-only: Android stores collision vectors uncompressed (`CollisionVector` is a `CVector`), so no name; our `DecompressTranslationVector` needs parentheses round each quotient (#1830), as if it called this | ColModel.cpp's first copy (CompressedFloat.h) | no name |
| 4102f0 | `CColModel::GetLevel()` | `mov al, [ecx + 28h]`, `m_level` at 0x28; first of ColStore.cpp's copies, and `RemoveCol` is the file's one read of `m_level` | ColStore.cpp | **matching** |
| 410300 | `return 0xFF` | between ColModel.h's `GetLevel` and BaseModelInfo.h's `HasColModel` in ColStore.cpp's copies; nothing in either header returns 255 | ColStore.cpp | no name |
| 410330 | `CBaseModelInfo::GetColModel()` | after `HasColModel` and `DoesItOwnTheColModel`, all three used by `RemoveCol`; streaming.cpp doesn't emit it once `GetBoundRadius` is Android's | ColStore.cpp | **matching** |
| 411580 | `(int16)(f * 128)`, `fmul 128` and `jmp __ftol2`: compresses one collision coordinate | PC-only, as 40ef90; first of Collision.cpp's copies, just ahead of `DecompressTranslationVector` (411590) | Collision.cpp | no name |
| 411e10 | a constructor zeroing a member at 0x328 (`mov eax, ecx`, `mov [eax + 328h], 0`) | last of Collision.cpp's copies, after `CPedIntelligence::FindTaskActiveByType`; no class we or Android have puts a member at 0x328 there | Collision.cpp | no name |
| 49cc10 | bare `ret` | after `CStuntJumpManager::Shutdown`, before tag.cpp's copies; stuntjump.cpp's functions are all placed, and neither file's compile lists an empty inline | stuntjump.cpp or tag.cpp | no name |
| 70f990 | `mov eax, ecx / ret` (an empty constructor, or `return this`) | in StencilShadows.cpp's in-file inlines, between `sub_70F950` and `sub_70f9b0`, with `nullsub_449` (70f9a0) after it: likely the constructor and destructor of a class defined there | StencilShadows.cpp | no name |
| 747130 | `(arg >> 24) & 1` | osw.cpp, just ahead of `CGamma`; bit 24 of a key message's lParam is the extended-key flag, but nothing names it | osw.cpp | no name |
| 747140 | `(int8)p[2] & 0xFF` | osw.cpp, as above | osw.cpp | no name |
| 747150 | `*p & 0xDFFFFFFF` | osw.cpp, as above (bit 29 of an lParam is the context code) | osw.cpp | no name |
| 747160 | `CGamma::CGamma()` | `mov eax, ecx / ret` right before the destructor's copy, both just ahead of `CGamma::init`, where the class is defined; an empty inline constructor leaves gamma's initialiser (855fc0) as it was | osw.cpp | **matching** |
| 747170 | `CGamma::~CGamma()` | the bare `ret` the initialiser hands atexit (856c80) already proves an empty destructor; it's listed by osw.cpp's compile | osw.cpp | **matching** |
| 4cd820 | `_rwD3D9NativeTextureRead`, the game's own copy | the only reference is RenderWare's driver table in d3d9device.c (`rwSTANDARDNATIVETEXTUREREAD`, data at 7f74d0), so RenderWare's own d3d9texdic.obj isn't linked; it follows `_rwD3D9NativeTextureWrite` (4cd4d0) in game text, as src/Game/RwStuff/d3d9texdic.c says | Game/RwStuff/d3d9texdic.c | asm: 1472 bytes, C, not attempted |

**Learned:** a `try-func.py --all --flags /J` run breaks no game function, only 11 RenderWare ones (VC6 builds them), and
403de0 says the first game object had `_CHAR_UNSIGNED`. And an inline used only inside another inline's body gets a copy
too, which decides which of two same-bytes names each copy is (both in docs/symptoms).

**Decided:** `CModelInfo::GetBoundingBox(int)` is streaming.cpp's (Android's `GetBoundRadius`), so 406e00's row is
`CBaseModelInfo::GetBoundingBox` now and carctrl.cpp's 424200 stays `GetColModel(int)`. `RemoveCol` calls `GetLevel()` where
Android reads `m_level`, as this file has `GetLevel`'s copy and nothing else in it reads the member.

**Next:** whether to build the game with `/J` is the maintainer's call (a build-wide flag, not per file); with it and a
`<locale.h>` (or a C++ library header) in Building.cpp, 403de0 would match. 4cd820 can be written from its asm.
