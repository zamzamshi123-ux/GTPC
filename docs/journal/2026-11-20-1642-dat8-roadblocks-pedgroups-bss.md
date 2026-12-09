# 2026-11-20: dat8, roadblocks.cpp's and PedGroup.cpp's `.bss` heads, and osw.cpp's `.data` (#2746)

**Done:** two files' `.bss` sections grew at their front to the original's start, with the statics their headers
declared and nothing defined. `data-rows.py --grow` moved their rows:

| file | range | how |
|-|-|-|
| roadblocks.cpp | a43438-a43588 | `InOrOut` (plain), then `NumRoadBlocks = 0` and `bGenerateDynamicRoadBlocks = false` |
| PedGroup.cpp | c098d0-c098f0 | `ms_activeGroups` and `ScriptReferenceIndex` (plain, reversed), then `ms_bIsPlayerOnAMission = false` and `ms_iNoOfPlayerKills = 0` |

Both are Android's definitions in Android's order. The plain ones come out reversed and the zero-initialised ones in
definition order, ahead of the header constants
([2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)).
The initialisers are class K (#3296). With `= {0}` on InOrOut as well, it came out after NumRoadBlocks, which is
Android's order but not the original's, so it's left plain. PedGroup.cpp is count-fragile (5f8180). Defining
statics the header already declares adds no symbol, and `try-func.py --all` agrees.

**osw.cpp's `.data`** (8d6214-8d624c, 0x38 bytes) was only `GcurSelVM` (8d6220). The rest were externs into the asm.
They're defined now, in the original's order, with the values the asm has:
- `nCodeCheckEnabled` (32);
- `videoModeNotSelected` and `ForegroundApp` (TRUE);
- `GcurSelVM` (-1);
- `AppClassName` ("Grand theft auto San Andreas");
- `memFuncs` (CMemoryMgr's Malloc, Free, Realloc and Calloc);
- the CPU vendor buffer ("UnknownVendr"), which GetCPUVendor's cpuid fills;
- `nVideoModeListSubSystem` (-1).

The buffer was IDA's `aUnknownvendr_0`. It's `cpuVendor` now under #3299, and its alias row follows the new name.
GcurSelVM's 4-byte row went back to asm for a moment, so that data-rows.py could place the whole section as one.
Android's osw.cpp has `GcurSelVM` as well, but none of the others. data-coverage.py found `AppClassName`'s string by
its bytes, at aGrandTheftAuto (872ed8), but the link needs a name for it: osw.cpp's config/aliases/ has a row for the
literal now (what `data-rows.py --aliases` adds). Without it, the pointer linked as 0 and the build stopped matching.

**Gates:** see the pull request. data-coverage.py before (main, ff7d935ad) and after: `.bss` 0x8aa4 bytes in 36 files to
0x8934 in 34, `.data` 0x1b53 in 38 to 0x1b1f in 36.
