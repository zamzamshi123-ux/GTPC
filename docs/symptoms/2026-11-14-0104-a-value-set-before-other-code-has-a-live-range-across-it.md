# A value set before other code has a live range across it, wherever the scheduler puts its store

Folded into docs/decompiling.md#dual-matches on 2026-11-14.

Family: locals

**Symptom:** a loop counter and a default (`free_index = -1`) are stored late in the original, after the code ahead of
the loop, yet the original keeps the counter in ebp with esi and edi free in the loop, and the default in memory
(`push ecx` for its slot), where cl puts both in scratch registers. The colour log has the counter coloured before the
loaded values and given ecx, with esi, edi and ebx all free. `CTheScripts::AddToListOfConnectedLodObjects` (470980).

**Try:** give them their values before the code ahead of the loop (`int32 loop = 0; int32 free_index = -1;` at the top,
then `while (loop < 10) { ...; loop++; }` with no `loop = 0` in a `for`). The live ranges then cross the pool reads
and their scratch registers, so the counter gets ebp and the default no register at all; the scheduler still moves the
two stores down to where the original has them. Steam's VC10 copy shows which of the two the source set first (it
keeps both in memory, in source order). 470980 became dual with it.
