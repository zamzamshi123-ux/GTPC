# VC6 carries a constant stored to a field into a later `+=` across a branch, unless an index assigned in that block addresses it

Family: order

**Symptom:** the SDK object updates a field it set a few lines earlier with a read-modify-write that keeps the constant
in a register (`mov [ebp+8], eax` with 12 in eax, then `add [ebp+8], eax` and `or word ptr [ebp+0ch], cx` after a test),
where ours stores the folded result as an immediate (`mov dword ptr [ebp+8], 18h`, `mov word ptr [ebp+0ch], 6`).
Here VC6 (9044) knew the stored value through the conditional jump and folded `stride += 12` and `geometryFlags |= 4`
into the stores. `_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680, a draft), the CPU-skinned branch's positions and
normals. In a test file none of these stops the folding: the `->` or `[0]` spelling of either access, a copy of the
pointer, `x = x + 12`, the first two stores in the other order, a literal or a separate `offset` local for the declaration's Offset.

**Try:** a store through `p[stream]` with `stream = 0;` assigned inside the conditional block stops it. Then the
Offset read is still the 12 in a register (as `mov si, ax` in the SDK object) and the flags become `or word ptr
[ebp+0ch], cx`, as in the SDK object, but the `+=` becomes `mov edx, eax; add edx, eax; mov [ebp+8], edx` rather than
the SDK's `add [ebp+8], eax`, and the new variable moves the frame. The same `stream = 0;` at the top of the branch,
where it dominates both blocks, is propagated first and changes nothing. Not solved: no natural form found yet.
