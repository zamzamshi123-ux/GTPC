# Game/Unknown's 77 functions at 401000–403d5f are a dongle library, not game code

Folded into docs/decompiling.md#hand-written-assembly on 2026-11-15.

Family: game

**Symptom:** `config/functions.csv` files the 77 functions from `MD5Init` (401000) to `sub_403D07` (403d07, ending at
403d5f) under `Game/Unknown`, chunk #1, because they come before the first game object and `tools/gen-units.py` had no
file before them to give them. None of them is game code. They are one third-party object, Aladdin's HASP dongle API, linked
first and never called:

- **Their data is a section of its own.** Every global they touch is in `_TEXT_HA` (c9e000–caebff, the section after
  `.data`), and nothing else in the exe touches `_TEXT_HA`: of its 261 labels, none is referenced from any asm file outside
  401000–403d5f. Nothing outside the range calls into it (the one mention, `jmp _sub_402FCF+18` in SecuROM-moved 474750, is junk
  decoded after that function's `ret`), and only sub_403D07 has no caller inside it.
- **The strings name it.** In `deps/game/gta_sa.exe`'s `_TEXT_HA` (the compact exe's copy of c9e000–c9e7ff is scrambled):
  `ALADDIN` (c9e1c1, beside the flag byte sub_402A36 tests), `HASPUT16.DLL` (c9e41c, loaded by sub_4033F5), `HASPDOSDRV`
  (c9f0dc), `NETAPI32.DLL`/`Netbios` and the whole Winsock list (the network dongle's transport), and the Terminal Server
  probe strings. The rest of `_TEXT_HA` is code kept as data: sub_4033F5 and sub_403B7D call it through `[unk_c9e9c7]`.
- **The entry has the API's shape.** sub_403D07 takes nine cdecl arguments, service, seed, port, two passwords and four
  out pointers, treats services `>= 32h` (50) differently, passes them in registers to sub_4033F5 and writes eax, ebx,
  ecx and edx back through the pointers: that is the HASP4 `hasp()` call. The game never calls it, so the object must have
  been on the link line as an `.obj`, which links whether used or not, first, which is why it sits at 401000.
- **Neither compiler made it.** The functions are unaligned (game objects start on 16-byte boundaries from 403d60), most
  are hand-written assembly (carry-flag results, register arguments, `pushad`/`push ds`), and the MD5 code and sub_4032A4
  share a non-cl prologue and `leave` (docs/symptoms/2026-11-12-1049-the-md5-object-is-prebuilt.md). Android has no MD5,
  no HASP and no `_TEXT_HA`.

**Try:** file all 77 under a library unit, `Libraries/HASP`: like the other `Libraries/*` units they're left out of
`report.py`'s progress and get no chunk issue, and stay in asm. No game unit can compile them, so nothing was written for
them in `src/` and nothing was tried with `try-func.py` (task deliverable 2 doesn't apply: no existing unit fits). Durable
form, for the maintainer: a `RANGES` entry in `tools/gen-units.py`, `(0x401000, 0x403d60, f"{LIBRARIES}/HASP")`, before
regenerating `functions.csv`. The rows by hand (only the unit changes) are below. Separately, 403d60
(`vector_constructor_403D60`) and 403d90 (`sub_403D90`) are matched in `src/Game/Buildings/Building.cpp`
(`config/matched/Game/Buildings/Building.csv`, `??_H` and `CBaseModelInfo::GetNumRefs`) but still filed `Game/Unknown`;
their rows should say `Game/Buildings/Building.cpp`. gen-units' neighbour fallback still gives them `Game/Unknown` after the
range is added (neither name is in Android, and no file comes before them), so those two need a hand edit or a gen-units
change. With all 79 moved, chunk #1 has nothing left.

## Per function

All 77 are confidence **high**: each is either reached only from inside the range (callers listed) or touches only
`_TEXT_HA`, and the range as a whole is identified by the points above. "Rewritten" is `config/rewritten.csv`'s kind.

| Address | Size | Name | Rewritten | Proposed unit | Evidence | Confidence |
|---|---|---|---|---|---|---|
| 401000 | 74 | MD5Init | moved | Libraries/HASP | MD5 (C, prebuilt object, docs/symptoms/2026-11-12-1049-*); called only by initMD5 | high |
| 40104a | 321 | MD5Update | moved | Libraries/HASP | MD5; called by MD5Final and sub_4033CD only | high |
| 40118b | 350 | MD5Final | moved | Libraries/HASP | MD5; reads its padding at unk_c9e068 in `_TEXT_HA`; called by md5 only | high |
| 4012e9 | 3282 | MD5Transform | moved | Libraries/HASP | MD5; called by MD5Update/MD5Final only | high |
| 401fbb | 949 | sub_401FBB | moved | Libraries/HASP | hand-written: `GetProcAddress` of KERNEL32 names (`_TEXT_HA` c9e1d1…c9e896) into `_TEXT_HA` slots; called by sub_4033F5 only | high |
| 402370 | 336 | sub_402370 |  | Libraries/HASP | hand-written: Terminal Server probe (`wtsapi32.dll`, `wfapi.dll`, `ProductOptions`, `Terminal Server` at c9e0ca–c9e1a8); called by sub_401FBB only | high |
| 4024c0 | 581 | sub_4024C0 |  | Libraries/HASP | hand-written: stores the addresses of the stubs below (and of the `_TEXT_HA` code at unk_c9e9cf) into a callback table in `_TEXT_HA`; called by sub_4033F5 only | high |
| 402705 | 18 | sub_402705 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402717 | 99 | sub_402717 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 40277a | 83 | sub_40277A |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4027cd | 58 | sub_4027CD |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402807 | 155 | sub_402807 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4028a2 | 404 | sub_4028A2 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402a36 | 211 | sub_402A36 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b09 | 26 | sub_402B09 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b23 | 19 | sub_402B23 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b36 | 10 | sub_402B36 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b40 | 11 | sub_402B40 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b4b | 17 | sub_402B4B |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b5c | 47 | sub_402B5C |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402b8b | 148 | sub_402B8B |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402c1f | 409 | sub_402C1F |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402db8 | 13 | sub_402DB8 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402dc5 | 9 | sub_402DC5 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402dce | 36 | sub_402DCE |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402df2 | 53 | sub_402DF2 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e27 | 30 | sub_402E27 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e45 | 34 | sub_402E45 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e67 | 22 | sub_402E67 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e7d | 18 | sub_402E7D |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e8f | 10 | sub_402E8F |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402e99 | 82 | sub_402E99 |  | Libraries/HASP | hand-written: `LoadLibraryA`/`GetProcAddress` of `NETAPI32.DLL`/`Netbios` (c9e429, c9e436); in sub_4024C0's table | high |
| 402eeb | 11 | sub_402EEB |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402ef6 | 9 | sub_402EF6 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402eff | 17 | sub_402EFF |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f10 | 20 | sub_402F10 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f24 | 24 | sub_402F24 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f3c | 24 | sub_402F3C |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f54 | 22 | sub_402F54 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f6a | 19 | sub_402F6A |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f7d | 20 | sub_402F7D |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402f91 | 20 | sub_402F91 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402fa5 | 21 | sub_402FA5 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402fba | 21 | sub_402FBA |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402fcf | 20 | sub_402FCF |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table; the `jmp _sub_402FCF+18` in 474750 is junk after that SecuROM-moved function's `ret`, not a call | high |
| 402fe3 | 9 | sub_402FE3 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 402fec | 641 | sub_402FEC |  | Libraries/HASP | hand-written: loads `wsock32.dll` and resolves WSAStartup…WSACleanup (c9e442–c9e67c); in sub_4024C0's table | high |
| 40326d | 20 | sub_40326D |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403281 | 22 | sub_403281 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403297 | 13 | sub_403297 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4032a4 | 15 | sub_4032A4 |  | Libraries/HASP | empty `__stdcall` function of one argument (`ret 4`) with the MD5 object's prologue, jump to the epilogue and `leave`; in sub_4024C0's callback table | high |
| 4032b3 | 18 | sub_4032B3 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4032c5 | 18 | sub_4032C5 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4032d7 | 19 | sub_4032D7 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4032ea | 18 | sub_4032EA |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4032fc | 20 | sub_4032FC |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403310 | 7 | sub_403310 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403317 | 72 | sub_403317 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 40335f | 26 | sub_40335F |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403379 | 29 | sub_403379 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 403396 | 20 | sub_403396 |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4033aa | 8 | sub_4033AA |  | Libraries/HASP | hand-written stub (a few instructions) on a `_TEXT_HA` global or a resolved-API slot there; in sub_4024C0's callback table | high |
| 4033b2 | 11 | sub_4033B2 |  | Libraries/HASP | hand-written: calls the resolved `WSAGetLastError` slot (unk_c9e4f9); shared tail of the wsock32 stubs | high |
| 4033bd | 16 | initMD5 |  | Libraries/HASP | hand-written: `MD5Init(&ctx)` with ctx at unk_c9e000 (`_TEXT_HA`); in sub_4024C0's table | high |
| 4033cd | 18 | sub_4033CD |  | Libraries/HASP | hand-written: `MD5Update` on unk_c9e000; in sub_4024C0's table | high |
| 4033df | 22 | md5 |  | Libraries/HASP | hand-written: `MD5Final` on unk_c9e000, digest pointer unk_c9e058 in esi; in sub_4024C0's table | high |
| 4033f5 | 579 | sub_4033F5 |  | Libraries/HASP | hand-written: initialisation: `GetModuleHandleA` of KERNEL32/USER32/ADVAPI32.DLL, `HASPUT16.DLL` (c9e41c), then sub_401FBB, sub_4024C0, sub_403B03, and a call into the `_TEXT_HA` code at [unk_c9e9c7]; called by sub_403D07 only | high |
| 403638 | 137 | sub_403638 |  | Libraries/HASP | optimised C: 12 rounds of data-dependent rotates (block cipher round); called by sub_40374C only | high |
| 4036c1 | 139 | sub_4036C1 |  | Libraries/HASP | optimised C: the inverse rounds; called by sub_403902 only | high |
| 40374c | 438 | sub_40374C | moved | Libraries/HASP | optimised C: encrypt wrapper over sub_403638/sub_403B7D; called by sub_403B03 only | high |
| 403902 | 513 | sub_403902 | moved | Libraries/HASP | optimised C: decrypt wrapper over sub_4036C1/sub_403B7D; called by sub_403B03 only | high |
| 403b03 | 122 | sub_403B03 |  | Libraries/HASP | hand-written: register-argument dispatcher (bh = 3Ch/58h → sub_40374C, 3Dh/59h → sub_403902), carry-flag results; called by sub_4033F5 only | high |
| 403b7d | 151 | sub_403B7D |  | Libraries/HASP | hand-written: `pushad`/`push es`/`push ds`, copies a block into unk_c9e0a8 and calls the `_TEXT_HA` code at [unk_c9e9c7] | high |
| 403c14 | 92 | sub_403C14 | moved | Libraries/HASP | hand-written: carry-flag check, calls sub_4027CD; called by sub_403B03 only | high |
| 403c70 | 24 | sub_403C70 | moved | Libraries/HASP | hand-written: carry-flag check; called by sub_403B03 only | high |
| 403c88 | 127 | sub_403C88 | moved | Libraries/HASP | hand-written: carry-flag check on unk_c9e0c4; called by sub_403B03 only | high |
| 403d07 | 89 | sub_403D07 |  | Libraries/HASP | hand-written: the 9-argument cdecl entry (service, seed, port, password 1, password 2, then four out pointers), moves them to registers, calls sub_4033F5 and writes eax/ebx/ecx/edx back; no caller anywhere in the exe | high |

## Row changes for config/functions.csv

Replace each line on the left of the arrow with the line on the right (only the unit changes):

```
401000,74,MD5Init,Game/Unknown -> 401000,74,MD5Init,Libraries/HASP
40104a,321,MD5Update,Game/Unknown -> 40104a,321,MD5Update,Libraries/HASP
40118b,350,MD5Final,Game/Unknown -> 40118b,350,MD5Final,Libraries/HASP
4012e9,3282,MD5Transform,Game/Unknown -> 4012e9,3282,MD5Transform,Libraries/HASP
401fbb,949,sub_401FBB,Game/Unknown -> 401fbb,949,sub_401FBB,Libraries/HASP
402370,336,sub_402370,Game/Unknown -> 402370,336,sub_402370,Libraries/HASP
4024c0,581,sub_4024C0,Game/Unknown -> 4024c0,581,sub_4024C0,Libraries/HASP
402705,18,sub_402705,Game/Unknown -> 402705,18,sub_402705,Libraries/HASP
402717,99,sub_402717,Game/Unknown -> 402717,99,sub_402717,Libraries/HASP
40277a,83,sub_40277A,Game/Unknown -> 40277a,83,sub_40277A,Libraries/HASP
4027cd,58,sub_4027CD,Game/Unknown -> 4027cd,58,sub_4027CD,Libraries/HASP
402807,155,sub_402807,Game/Unknown -> 402807,155,sub_402807,Libraries/HASP
4028a2,404,sub_4028A2,Game/Unknown -> 4028a2,404,sub_4028A2,Libraries/HASP
402a36,211,sub_402A36,Game/Unknown -> 402a36,211,sub_402A36,Libraries/HASP
402b09,26,sub_402B09,Game/Unknown -> 402b09,26,sub_402B09,Libraries/HASP
402b23,19,sub_402B23,Game/Unknown -> 402b23,19,sub_402B23,Libraries/HASP
402b36,10,sub_402B36,Game/Unknown -> 402b36,10,sub_402B36,Libraries/HASP
402b40,11,sub_402B40,Game/Unknown -> 402b40,11,sub_402B40,Libraries/HASP
402b4b,17,sub_402B4B,Game/Unknown -> 402b4b,17,sub_402B4B,Libraries/HASP
402b5c,47,sub_402B5C,Game/Unknown -> 402b5c,47,sub_402B5C,Libraries/HASP
402b8b,148,sub_402B8B,Game/Unknown -> 402b8b,148,sub_402B8B,Libraries/HASP
402c1f,409,sub_402C1F,Game/Unknown -> 402c1f,409,sub_402C1F,Libraries/HASP
402db8,13,sub_402DB8,Game/Unknown -> 402db8,13,sub_402DB8,Libraries/HASP
402dc5,9,sub_402DC5,Game/Unknown -> 402dc5,9,sub_402DC5,Libraries/HASP
402dce,36,sub_402DCE,Game/Unknown -> 402dce,36,sub_402DCE,Libraries/HASP
402df2,53,sub_402DF2,Game/Unknown -> 402df2,53,sub_402DF2,Libraries/HASP
402e27,30,sub_402E27,Game/Unknown -> 402e27,30,sub_402E27,Libraries/HASP
402e45,34,sub_402E45,Game/Unknown -> 402e45,34,sub_402E45,Libraries/HASP
402e67,22,sub_402E67,Game/Unknown -> 402e67,22,sub_402E67,Libraries/HASP
402e7d,18,sub_402E7D,Game/Unknown -> 402e7d,18,sub_402E7D,Libraries/HASP
402e8f,10,sub_402E8F,Game/Unknown -> 402e8f,10,sub_402E8F,Libraries/HASP
402e99,82,sub_402E99,Game/Unknown -> 402e99,82,sub_402E99,Libraries/HASP
402eeb,11,sub_402EEB,Game/Unknown -> 402eeb,11,sub_402EEB,Libraries/HASP
402ef6,9,sub_402EF6,Game/Unknown -> 402ef6,9,sub_402EF6,Libraries/HASP
402eff,17,sub_402EFF,Game/Unknown -> 402eff,17,sub_402EFF,Libraries/HASP
402f10,20,sub_402F10,Game/Unknown -> 402f10,20,sub_402F10,Libraries/HASP
402f24,24,sub_402F24,Game/Unknown -> 402f24,24,sub_402F24,Libraries/HASP
402f3c,24,sub_402F3C,Game/Unknown -> 402f3c,24,sub_402F3C,Libraries/HASP
402f54,22,sub_402F54,Game/Unknown -> 402f54,22,sub_402F54,Libraries/HASP
402f6a,19,sub_402F6A,Game/Unknown -> 402f6a,19,sub_402F6A,Libraries/HASP
402f7d,20,sub_402F7D,Game/Unknown -> 402f7d,20,sub_402F7D,Libraries/HASP
402f91,20,sub_402F91,Game/Unknown -> 402f91,20,sub_402F91,Libraries/HASP
402fa5,21,sub_402FA5,Game/Unknown -> 402fa5,21,sub_402FA5,Libraries/HASP
402fba,21,sub_402FBA,Game/Unknown -> 402fba,21,sub_402FBA,Libraries/HASP
402fcf,20,sub_402FCF,Game/Unknown -> 402fcf,20,sub_402FCF,Libraries/HASP
402fe3,9,sub_402FE3,Game/Unknown -> 402fe3,9,sub_402FE3,Libraries/HASP
402fec,641,sub_402FEC,Game/Unknown -> 402fec,641,sub_402FEC,Libraries/HASP
40326d,20,sub_40326D,Game/Unknown -> 40326d,20,sub_40326D,Libraries/HASP
403281,22,sub_403281,Game/Unknown -> 403281,22,sub_403281,Libraries/HASP
403297,13,sub_403297,Game/Unknown -> 403297,13,sub_403297,Libraries/HASP
4032a4,15,sub_4032A4,Game/Unknown -> 4032a4,15,sub_4032A4,Libraries/HASP
4032b3,18,sub_4032B3,Game/Unknown -> 4032b3,18,sub_4032B3,Libraries/HASP
4032c5,18,sub_4032C5,Game/Unknown -> 4032c5,18,sub_4032C5,Libraries/HASP
4032d7,19,sub_4032D7,Game/Unknown -> 4032d7,19,sub_4032D7,Libraries/HASP
4032ea,18,sub_4032EA,Game/Unknown -> 4032ea,18,sub_4032EA,Libraries/HASP
4032fc,20,sub_4032FC,Game/Unknown -> 4032fc,20,sub_4032FC,Libraries/HASP
403310,7,sub_403310,Game/Unknown -> 403310,7,sub_403310,Libraries/HASP
403317,72,sub_403317,Game/Unknown -> 403317,72,sub_403317,Libraries/HASP
40335f,26,sub_40335F,Game/Unknown -> 40335f,26,sub_40335F,Libraries/HASP
403379,29,sub_403379,Game/Unknown -> 403379,29,sub_403379,Libraries/HASP
403396,20,sub_403396,Game/Unknown -> 403396,20,sub_403396,Libraries/HASP
4033aa,8,sub_4033AA,Game/Unknown -> 4033aa,8,sub_4033AA,Libraries/HASP
4033b2,11,sub_4033B2,Game/Unknown -> 4033b2,11,sub_4033B2,Libraries/HASP
4033bd,16,initMD5,Game/Unknown -> 4033bd,16,initMD5,Libraries/HASP
4033cd,18,sub_4033CD,Game/Unknown -> 4033cd,18,sub_4033CD,Libraries/HASP
4033df,22,md5,Game/Unknown -> 4033df,22,md5,Libraries/HASP
4033f5,579,sub_4033F5,Game/Unknown -> 4033f5,579,sub_4033F5,Libraries/HASP
403638,137,sub_403638,Game/Unknown -> 403638,137,sub_403638,Libraries/HASP
4036c1,139,sub_4036C1,Game/Unknown -> 4036c1,139,sub_4036C1,Libraries/HASP
40374c,438,sub_40374C,Game/Unknown -> 40374c,438,sub_40374C,Libraries/HASP
403902,513,sub_403902,Game/Unknown -> 403902,513,sub_403902,Libraries/HASP
403b03,122,sub_403B03,Game/Unknown -> 403b03,122,sub_403B03,Libraries/HASP
403b7d,151,sub_403B7D,Game/Unknown -> 403b7d,151,sub_403B7D,Libraries/HASP
403c14,92,sub_403C14,Game/Unknown -> 403c14,92,sub_403C14,Libraries/HASP
403c70,24,sub_403C70,Game/Unknown -> 403c70,24,sub_403C70,Libraries/HASP
403c88,127,sub_403C88,Game/Unknown -> 403c88,127,sub_403C88,Libraries/HASP
403d07,89,sub_403D07,Game/Unknown -> 403d07,89,sub_403D07,Libraries/HASP
403d60,48,vector_constructor_403D60,Game/Unknown -> 403d60,48,vector_constructor_403D60,Game/Buildings/Building.cpp
403d90,16,sub_403D90,Game/Unknown -> 403d90,16,sub_403D90,Game/Buildings/Building.cpp
```

Equivalently: `sed -i -E '/^40[0-3][0-9a-f]{3},/{/^403d[69]0,/!s#,Game/Unknown$#,Libraries/HASP#}; /^403d[69]0,/s#,Game/Unknown$#,Game/Buildings/Building.cpp#' config/functions.csv`
(it changes exactly the 79 `Game/Unknown` rows: no other row from 401000 to 403fff has that unit).
