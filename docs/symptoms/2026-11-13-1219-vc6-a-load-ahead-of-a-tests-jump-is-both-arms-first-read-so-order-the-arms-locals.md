# VC6: a load ahead of a test's jump is both arms' first read, so order each arm's locals to start with it

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: flow

**Symptom:** the original has a member's load between a `cmp` and its jump (`cmp ecx, edx; mov edx, [ebx+4]; ja`), and
each arm then stores it to its own slot. The draft loads it in each arm: after the jump in one, and second in the
other, into another register (`mov ebp, [ebx+8]; mov ebx, [ebx+4]`). `_rpD3D9SkinVertexShaderAtomicRender` (7c8060),
the used bones' count in the two arms of the hierarchy's test. One local declared ahead of the test loads it there
too, but keeps it in a callee-saved register with no store in the arms.

**Try:** VC6 lifts an instruction both arms start with to ahead of the jump, when it's the same instruction in both.
Here one arm read `numUsedBones` first (its own test) and the other read `usedBoneList` first, and the second read was
the base pointer's last use, so the allocator preferred the base's register for it (`prefer: ebx:1` in the log) and the
two loads differed. Declaring `numUsedBones` ahead of `usedBoneList` in the upload's block makes both arms start with
the same load, which VC6 then lifts. The same lift is why two calls' common argument pushes sit ahead of a test in one
chain of `_rwSkinD3D9AtomicAllInOneNode` (7c7b90) and not in its twin: they're only lifted when the arms came out with
the same scratch registers.
