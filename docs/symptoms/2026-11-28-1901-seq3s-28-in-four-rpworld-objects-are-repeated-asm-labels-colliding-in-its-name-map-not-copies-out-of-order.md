# seq3's 28 in four rpworld objects are repeated asm labels colliding in its name map, not copies out of order

Family: tools

**Symptom:** seq3 (zsrv's scratch `fm/l7r/s/seq3.py`, run on `link7.py --compare`'s map and `--emulate-order
--compare`'s) reports `other_moved` 28 in 4 objects that aren't cl's, on every main since it was written. The rounds'
journals carried it as "plus 28 in four rpworld library objects", and
[11-27-0958](2026-11-27-0958-inline-copies-are-link-7s-hidden-order-21-own-functions-against-about-1076-copies-and-copy-order-changes-no-bytes-so-only-seq3-sees-it.md)
lists them (d3dxvec2, amdmath, d3dxvec3, d3dxfloat16). They aren't moves. cen9 found it (#3750
[7242828193](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242828193)), and doc72 checked it on
main 2ba09667f with `fm/doc72/kit/rpw.py`:

| object | seq3's moved | symbols | real map = emulated map, address for address | names repeated |
|-|-|-|-|-|
| rpworld:d3dxvec2.obj | 10 | 21 | yes | 6: ProcPrologue, ScalarLoop, SIMDMatrix, TransformLoop, PostTransformLoop, ProcEpilog |
| rpworld:d3dxvec3.obj | 8 | 18 | yes | 6: the same |
| rpworld:d3dxfloat16.obj | 2 | 10 | yes | 2: ProcPrologue, ProcEpilog |
| rpworld:amdmath.obj | 8 | 32 | yes | 4: exception, ending, x5, x7 |

seq3 maps each emulated symbol's name to its address, `ea = {n: a for a, n, _ in emu[obj]}`, so a name that labels
several places keeps only the last one. Every real symbol with that name then looks up the same emulated address, and
the longest increasing run drops all but one of them.

**Try:** count only cl's objects (`src_moved`), as the journals' totals already did, and drop the "+28". A tool that
keys symbols by name has to handle a name repeated within one object: key by name and occurrence, or skip an object
whose real and emulated lists are equal. seq3 is a scratch tool, not one of tools/'s, so the fix goes in its kit.
Other scratch counters that build a name-to-address map per object (seq2, cen6) are worth checking the same way.
