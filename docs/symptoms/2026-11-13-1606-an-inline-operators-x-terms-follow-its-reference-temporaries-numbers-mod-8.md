# An inline operator's x terms follow its reference temporaries' numbers mod 8

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** `v = (v + w) / 2.0f;` on two members through `this` (CVector's inline `operator+` taking references)
adds the y and z terms the original's way round but the x term the other way: `fld [esi+44h]; fadd [eax]` against the
original's `fld [esi+74h]; ... fadd [esi+44h]`. Swapping the operands turns y and z round as well.

**Try:** read the `commute` line for the x term: `add [$T43564$1791+0] 1.e008 [$T43565$1875+0] 1.6008`. Each operand
is a read through one of the front end's reference temporaries, and its rank is the pointer's hash times 256, of which
only the number's last three bits survive (1791 & 7 = 7 against 1875 & 7 = 3). The y and z terms are computed
addresses (`(add $T #4)`), ranked by the whole number, which is why they don't move with it. In
`CTrain::ProcessControl` (6f86a0) the numbers don't step by one per symbol: the first initialised named local added
anywhere ahead of the line takes them from 1791/1875 to 1876/1856, as numbers freed earlier are taken again, and three
(`int zz1 = 0; int zz2 = 0; int zz3 = 0;` right before the line, or ahead of the matrix code further up) give
1878/1858 and 1885/1880, both x terms the original's way and the whole function byte for byte. Unused bracket pairs
don't move these numbers (brackets renumber C2's own `tv` temporaries, not `$T` ones: 2026-11-13-0431). So the
original has that many more named locals (or other front-end symbols) ahead of the statement; a reference local in
place of a repeated call is one (`CColModel &c = CModelInfo::GetColModel(i);` for a call made once), and one that
replaces two calls can be one fewer.
