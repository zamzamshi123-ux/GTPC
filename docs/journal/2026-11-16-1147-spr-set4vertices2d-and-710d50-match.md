# 2026-11-16: Set4Vertices2D (x2) and sub_710d50 match with a vertex pointer set again per vertex

**Done:** matched `CSprite::Set4Vertices2D` 70e1c0 (was 54 bytes off) and 70e2d0 (148) in Sprite.cpp, and `sub_710d50`
710d50 (326) in StencilShadows.cpp, the last three drafts of #300's that were scheduler-order problems. All three
take one form: the vertex pointer is set again before each vertex (`pv = &maVertices[1];`, or `pVertices = &pBase[k];`).
This is tagged FAKEMATCH #2826, because Android steps with `pv++`, and that gives `add eax, 1Ch` on PC.

**Learned:** the idasched simulator (ida/sched/kit, copied to the worktree's build/sch) with an edge search was what
pointed at it. Adding single DAG edges and re-simulating showed that the original needs an earlier vertex's stores
ordered before the next vertex's accesses: rhw -> the next U/V stores, vertex 1's y store -> BottomRightrgba's load.
Memory edges alone got the replay to 37 of 81 nodes, which ruled out frame and parameter aliasing. With one pointer
definition, C2 gives no edge between accesses at different constant offsets. With a new definition per vertex it gives
edges between every vertex's accesses. The first source variant built on that matched.
See docs/symptoms/2026-11-16-1147-a-pointer-set-again-per-group-gives-the-groups-memory-edges.md.

**Next:** other drafts whose stores through one pointer come out interleaved across groups (vertex buffers, arrays of
structs written member by member) may take the same form, also tagged under #2826.
