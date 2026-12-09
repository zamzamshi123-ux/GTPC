# A struct local declared in its block lets its member stores wait behind later pointer loads

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a `RECT` and a `POINT` filled member by member and passed by address to one call: every instruction is the
original's, but the stores of the two registers that hold the offsets come a few instructions earlier than the
original's, which has them after the call's first pushes and after the load of another argument through a pointer
(`mov edx, [edi+0Ch]` ahead of `mov [esp+24h], eax`). `_rwD3D9RasterUnlock` (4ca290), 23 bytes. The scheduler's log
shows why: each store has the later load as a successor (`succ: 25/0 22/0 15/0 14/0`, 22 being `mov edx, DWORD PTR
[edi+12]`), so it has to come first.

**Try:** declare the structs in the block that fills and passes them (`else { RECT rect; POINT point; ... }`), not at
the top of the function. The stores then don't have the load as a successor, their height drops below the pushes', and
the function matched. The same scoping lets cl put a spill in such a struct's slot while it isn't live
(`rwD3D9RasterCopyQuad`, 4caae0: the original keeps a spilled offset in `point`'s first slot, and its frame only adds
up with that).
