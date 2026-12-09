# A header chain's member lists can be compared with the DWARF's through clang's AST

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: tools

**Symptom:** a count-fragile function (#1602: `??0CTaskComplexSequence@@QAE@XZ` must be 7 mod 64 for
`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`, 5f8180) is decided by every symbol in the 96 game headers ahead of it,
so the gap between our headers and the original's has to be measured for all of them at once, not header by header.

**What worked:** preprocess the unit with its own flags (`CL.EXE` with `build.compiler(src)`'s flags, `/showIncludes /P`),
cut the `.i` at the `#line 1 "...TaskBasic.h"` marker, and dump it with
`clang++ -cc1 -fsyntax-only -triple i686-pc-windows-msvc -fms-extensions -fms-compatibility -w -ast-dump=json` (a handful
of errors from the CRT's `wchar_t` and RenderWare's `__asm` don't stop it). Map each node's `offset` to a file from the
`.i`'s `#line` markers, as clang's `file` is the `.i`. Do the same for Android's generated headers
(`../gtasa-android/build/dwarf-headers`, all of `Code/**/*.h` but `jpeg/`, `-triple armv7-none-linux-androideabi` and
clang's resource include dir), whose classes are the DWARF's with artificial members already left out. Then compare each
class by name: data members, methods as (name, parameter count), statics. For PedGroup.cpp the classes we have ahead of
TaskBasic.h lack about 634 of the original's members' symbols (counting a method as 1 + its parameters), have 76 the
original lacks, and miss whole classes worth about 245 more (`CHandShaker` and `SCamColVars` in Camera.h, the decision
maker classes the DWARF puts with PedIntelligence.h, `CPedTaskPair`'s home PedAttractor.h, which the original's PedGroup.h
needs for its by-value arrays), before free functions, enumerators, globals and inline bodies' locals, which this doesn't
count. A one-value window can't be reached by filling a few of them in.
