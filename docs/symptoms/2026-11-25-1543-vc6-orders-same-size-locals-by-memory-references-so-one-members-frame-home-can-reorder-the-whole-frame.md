# VC6 orders same-size locals by memory references, so one member's frame home can reorder the whole frame

Family: locals

**Symptom:** a VC6 function's struct locals sit in another order than ours (`cp` below `edge1` and `edge2` in the
exe, above them in ours), and the frame order is treated as a second target next to a missing frame home. Seen in
_rpD3D9VertexDeclarationInstTangent (754e20, #3024, d3d9vertexdeclaration.c:1581), where vcv's
[11-25-1407](2026-11-25-1407-an-inlined-rwfastrealtouint32-is-an-asm-block-so-vc6-treats-it-as-a-call-for-memory-and-the-x87-stack.md)
left both as the target.

**Try:** count each local's memory references before looking for an order lever. VC6's frame list is cl 13's
([the stack frame](../decompiling.md#the-stack-frame), "Under VC6"): sorted by size, then by references, most first,
and only operands still in memory count. In a small frame the list is the order, so of three 12-byte vectors the one
with the most memory references gets the lowest offset. vcf (#4138, 2026-11-25; VC6 listings counted with
`~/.cache/gtasa-pc/fm/vcf/h/frefs.py`, toys in `fm/vcf/m/f1.c` and the 192-function sweep `m/sw/`) measured
InstTangent:

| Form | Memory references | Frame |
|---|---|---|
| plain | edge1 7, edge2 6, cp 6 | edge1 3Ch, edge2 48h, cp 54h |
| main (cp.y read through a volatile) | cp 8, edge1 7, edge2 6 | cp 3Ch, edge1 48h, edge2 54h = the exe |

cp's two more are cp.y's store and its `fmul` operand. Declaration order, cp declared first and first-reference order
change nothing (f1.c's `t_base` and `t_cpfirst`, and the sweep). A tie changes nothing either (the toy's `t_vol`:
cp 5 against edge2 5, edge2 stays first).

So the exe's frame order isn't a separate constraint: it follows from cp.y having a frame home. Any form that gives cp.y
its home gets the frame for free. A homed member adds its store and reloads to its whole struct's count, so one member
can move a struct past its neighbours. Why VC6 homes cp.y and not cp.x is the other half
([11-25-1543](2026-11-25-1543-vc6-homes-the-struct-member-defined-first-of-two-live-across-a-test-unless-its-also-live-past-the-join.md)).

**Issues:** #3024 (frame part explained; the tag stays, see the other half).
