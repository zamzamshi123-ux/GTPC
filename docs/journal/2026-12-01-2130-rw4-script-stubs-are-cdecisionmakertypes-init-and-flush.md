# 2026-12-01: script.obj's two empty stubs are CDecisionMakerTypes' Init and Flush (#4475, closes #4561)

**Done:** script.obj's last copy out of order is in place. The original has EmptyScriptFunction3 (4650e0) in the end
batch, between CDecisionMaker() (4650a0) and CDecisionMakerTypes() (4650f0). EmptyScriptFunction1 (4634f0, FAKEMATCH
#4561's `#ifdef` stub in PedIntelligence.h) sits right after CDecisionMaker::SetDefault (4634d0). Both are `ret`, and
nothing in the exe refers to either. They are PedIntelligence.h's `CDecisionMakerTypes::Init` and `Flush`, the copies
of a call from `CTheScripts::Init`.

**Evidence (libGTASA's DWARF):**
- In PedIntelligence.h, CDecisionMakerTypes' class (:1101) has in-class bodies for GetDecisionMakerTypes (:1141),
  ~CDecisionMakerTypes (:1150), Init (:1157) and Flush (:1162). After that come one-line declarations, from
  AddDecisionMaker (:1167) on.
- Init and Flush each take five lines: the declaration, the braces, one line between them, and a blank. Neither has a
  definition DIE or code on any platform.
- Both lines fall between CDecisionMaker() (:1015) and CDecisionMakerTypes() (:1230), and between SetDefault (:1052)
  and CPedIntelligence (:1294). Those are the windows the two stubs need.
- libGTASA's CTheScripts::Init inlines GetDecisionMakerTypes at script.cpp:3628. A call to an empty inline leaves no
  code, so the DWARF can't show an `->Init()` after it.

**Why the copies come out there (hld5's model):** a body that refers to a later body waits a pass (F), and waiting
bodies are written in key order at the end of the unit.
- With `void Init() { Flush(); }`, Init refers to the later Flush, so it waits. Its copy joins CDecisionMaker() (which
  waits on the later SetDefault) and CDecisionMakerTypes() in the end batch, between them.
- Flush doesn't wait, so its copy comes at its own key. That is right after SetDefault's, because Flush is defined
  right after SetDefault.
- One call explains both stubs. CDecisionMaker::ClearDecisions, the other empty member in the window, doesn't fit:
  called from CDecisionMakerTypes(), its copy comes after ~CDecisionMaker in the include run (`cen12`'s finding,
  re-measured).

**What's inferred:** Init's line is taken to be the call to Flush, and CTheScripts::Init's call to Init is inferred
from the two copies. Flush's place after SetDefault is fitted. libGTASA has it in the class, but this header defines
CDecisionMaker's bodies after the class where libGTASA has them in it, so an in-class Flush would come ahead of
SetDefault. All of this is written in comments next to the code.

**Count payment:** the two bodies add 5 symbols to every reader of PedIntelligence.h. PedGroup.cpp's 5f8180 (room
-3..+2) differed by 9 bytes without a payment. The payment is three declarations libGTASA's DWARF has (:1979-1984),
which no libGTASA unit defines, PC has no function for, and nothing calls: CInterestingEvents'
GetIgnoreEventsBehindPlayer, SetIgnoreEventsBehindPlayer and SetEventRadius. That is #4258's kind of payment.
PedGroup's AllocateDefaultTasks key is 41706 before and after (il-dump).

**Changes:**
- PedIntelligence.h: `void Init() { Flush(); }` goes in CDecisionMakerTypes' class.
- PedIntelligence.h: `inline void CDecisionMakerTypes::Flush() {}` replaces #4561's `#ifdef SCRIPT_DEFINES_NULLSUB_236` stub.
- PedIntelligence.h: three CInterestingEvents declarations come out, as the payment.
- script.cpp: `CTheScripts::Init` calls `GetDecisionMakerTypes()->Init()`. The define and EmptyScriptFunction3 go.
- config/matched: 4634f0 and 4650e0 take the new names.

Measured on main 8af47716b (both runs in the same worktree):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (cen6) | 24 in 9 objects | **21** in 8 (script 3 -> 0) |
| own functions out of place | 0 | 0 |
| `.text` in place (LINK 7) | 0x42ac4c | 0x42acd5 |
| objects at the original's address | 874/883 | 875/883 |
| LINK 7 image (`--link-only --link7`) | 1,530 bytes differ | **957** (-573) |
| strict | 20,133 exact, 0 SUSPECT | 20,160 exact, 0 SUSPECT |

Also:
- try-func --all: 0 failed. `--nonmatching` builds.
- check-relocation as main's; data-coverage 0x0 of 0xc3; no non-`.text` symbol moved (12,875).
- `.bss`: 0 of 1,036 objects differ.
- objcmp: 97 objects differ only in cl's numbered `$L`/`$T` EH labels (+1). With those normalised, every function of
  every object is byte-identical, apart from script.obj's two renames.
- cwprobe --full: every room as main's except TaskPolice 68dc60, from -27..+32 to -22..+32. Its one failing shift
  moves by 5.
- `count-windows.py --shifts -2:2 --check` passes, with the csv unchanged.

**Next:** #4561 can close: its `#ifdef` stub is gone.
