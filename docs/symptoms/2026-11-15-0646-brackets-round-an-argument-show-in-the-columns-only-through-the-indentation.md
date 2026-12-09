# Brackets round an argument show in libGTASA's columns only through the indentation

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: order

**Symptom:** one integer instruction is scheduled a cycle or two early, and the scheduler simulator (#2528) says another
node needs a priority one or two `height` steps higher, on a chain of x87 instructions that the early node isn't on.
6e52d0 `CRenPar::InterpolateAll`: `movsx ecx, byte ptr Par2.m_FlowX` came ahead of `push esi`. `push esi`'s height
comes from the Z/BigWaves/SmallWaves chain, and it needed +2. Single brackets, casts, locals and operand swaps hadn't
moved it.

**Try:** read the function's columns in libGTASA (`lines.py --cols`, here from its inlined copies in
FixVertexOnToLine). An extra `(` at the start of a line shifts every column on it by one, the same as one more tab of
indentation. Lines that start with a conversion row (`(Int8)(...)`, a cast, an implicit int-to-float) give the real
indentation, and the other lines of the same statement should match it. In InterpolateAll the `(Int8)(` lines start at
column 7, and the Z, BigWaves and SmallWaves lines read as starting one column later. So each argument was in brackets
(`(Par1.m_Z * (1.0f - I) + Par2.m_Z * I),`), and the brackets on BigWaves and SmallWaves are the two #615 nodes the
simulator asked for. To check a text, compile it with Android's r15c (`tools/cc.sh`, GTASA_CLANG=linux) in a small file
that calls it the way the original does, and compare `lines.py --obj --cols`. Before compiling anything, the simulator
shows which chain needs the nodes.
