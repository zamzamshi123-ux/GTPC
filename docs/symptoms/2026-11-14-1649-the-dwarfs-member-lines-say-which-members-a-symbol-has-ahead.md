# The DWARF's member lines say which members sit ahead of a pinned symbol

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: tools

**Symptom:** a count-fragile function decided by a member function's symbol number (#1602: `CTaskComplexSequence`'s
constructor, which `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` needs at exactly 7 mod 64) still misses
after its header's classes are put in the DWARF's order.

**What the DWARF shows:** every class's `DW_TAG_member` and `DW_TAG_subprogram` children keep their `decl_line`, so the
original's order within a class is known too, not only the classes'. `CTaskComplexSequence`'s data members are at
TaskBasic.h:2215-2224, after all its methods (the constructor is at 2087), where ours and Android's put them ahead of the
constructor. Moving them after the methods took 6 symbols off the constructor's number (`il-dump.py`: 41 to 35 mod 64).
A declaration such as `static void FinishAnimDieCB(CAnimBlendAssociation *, void *);` counts 3 (itself and its two
parameters).

**What's left over:** comparing each class's DWARF members with ours, everything else the original had ahead of the
constructor and we don't is mobile: a `Serialize` and a static `CreateTask` in nearly every class, and their bodies'
locals (`taskType`, `task`, the saved fields), which are the only `DW_TAG_variable`s with TaskBasic.h as their file ahead of
line 2069. PC's `CTask` vtable has no `Serialize`, so those can't come in, and the count can't be made the original's
from TaskBasic.h alone: the headers PedGroup.cpp includes ahead of TaskBasic.h, which are ours, count as well.

**Try:** to list a header's DWARF members by line, `llvm-dwarfdump --debug-info lib/armeabi-v7a/libGTASA.so` and keep the
DIEs whose `DW_AT_decl_file` ends in the header's name, with their parent's name; then compare them class by class, and
leave out what's mobile (`Serialize`, `CreateTask`, anything under `GenericGameStorage`).
