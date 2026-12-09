# VC6: a variable in different registers per arm was dropped in the first colouring pass

Family: locals

**Symptom:** under VC6 (RenderWare), the original keeps one variable in a different register in each arm of an if/else
(761170's `lighting`: ebx in the atomic arm, edi in the sector arm, copied to eax at the join), or keeps a variable
in a register over one region and in memory elsewhere (80e270's indexed `primCount`: esi with a store per case and a
reload on the default edge). Ours keeps the whole variable in one register, or none. VC6's first colouring pass is one
list sorted by prio. It splits nothing; ranges are only cut into pieces between passes. So one variable in several
registers means that variable lost its last free register in the FIRST pass and its pieces were coloured in a later
one. The fix is never "give it a register sooner": coloured whole in the first pass, it takes one register everywhere.

**Try:** read the first pass with vc6spill's `sphook` (`drop` lines name everything that loses its last register at
one pick) and find which pick must drop it. Then measure with a probe, not kept: a store of the variable to a
global, placed in a block of loop depth d, adds about 2^d x (ranges referenced in that block) to its prio. In 761170 one
read of `lighting` at the top of the inner light loop moved it from prio -58 to -14, above curLight's -28, so it took
ebx first and the atomic arm's sector loop matched the SDK object (197 -> 148 off). The rest stayed off because
lighting was then one range in ebx in both arms. The same probe on 80e270's indexed primCount (prio -46 -> 6 or 58)
colours it whole in ebp, which is further off. Each draft's `(rwcol)` note gives the exact requirement. Constant
stores (0, 1, 4, 15) placed next to the loser don't move it: a constant piece only matters if its own weight becomes
positive.
