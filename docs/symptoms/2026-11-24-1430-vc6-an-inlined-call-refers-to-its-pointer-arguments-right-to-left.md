# VC6: an inlined call refers to its pointer arguments right to left, so the last one is the first-referenced local

Family: locals

**Symptom:** a helper written out in its caller swaps two registers between locals whose priorities tie. In
_rwD3D9DecompressDXT1 (81e720, #2547), writing `sub_81e720_inline` out with a `threeColours` flag leaves col_2 and
col_3 in each other's registers (ebx and ebp) for DecodeColorBlock's loads. VC6's `colour` log (`tools/logging-cl.py
--vc6`) shows both at prio -248, with the tie decided by `order`. With the helper, col_3 has order 230 and col_2 229.
Written out, it's the other way round. The call `sub_81e720_inline(pBlock, &col_0, &col_1, &col_2, &col_3, &wrd)`
refers to its arguments right to left, so col_3 is referred to before col_2. Written out, the four-colour arm stores
col_2 first. The `$L` labels can't tell the two forms apart: the compiled file's labels are rwcore.lib's
d3d9dxttex.obj's, offset by one constant, either way.

**Try:** when a written-out helper swaps two tied locals, compare their `order` with the helper's argument list read
backwards. To keep the order, the written-out text has to refer to the locals in that reversed order without changing
the code. Here, putting the three-colour arm first with col_3's stores first is 122 lines off, and computing col_3
before col_2 in the four-colour arm is 141.
