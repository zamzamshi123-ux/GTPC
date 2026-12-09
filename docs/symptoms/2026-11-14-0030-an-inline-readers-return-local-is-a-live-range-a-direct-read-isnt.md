# An inline reader's return local is a live range of its own; a read straight through the pointer isn't

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a chain of reads through a moving pointer (`JumpTo = ReadInt32FromScript(pc); pc = &ScriptSpace[JumpTo];`
a few times over) keeps every value in eax (`mov eax, [SS+3]; mov eax, [eax+SS+3]; ...`), where the original turns
through the scratch registers (`mov eax, [SS+3]; mov ecx, [eax+SS+3]; mov esi, [ecx+SS+3]`, the last into the
pointer's own register, and the next value in edx). Or a value read off the pointer is read through it after a `lea`
(`lea ecx, [eax+SS+8]; mov ax, [ecx]`) where the original reads it from the base first (`mov ax, [ecx+SS+8]; lea ecx,
[ecx+SS+8]`). The colour log has a `_NewVar$` node for each read, prio 16-32, each preferring the register of the one
before. `CStreamedScripts::ReadStreamedScriptData` (470750) and `CTheScripts::ReadObjectNamesFromScript` (486720).

**Try:** read the value straight through the pointer, `JumpTo = *(Int32 *)pc; pc += 4;`. The inline's local
(`Int32 NewVar; CopyUnalignedInt32(&NewVar, PC); PC += 4; return NewVar;`) stays a live range that the allocator
colours, while the direct read leaves no node at all: the value is a temporary inside the next address and takes the
scratch rotation's next register. Both functions became dual with it (only the first jump's read mattered in 486720,
where its NewVar had taken eax after NumberOfUsedObjects's range). `CopyUnalignedInt32(&JumpTo, pc)` works too for some
of the reads, but all of them through it brings the ranges back as `_JumpTo$`. Look for this wherever a draft calls
the script readers in a row and only the registers differ.
