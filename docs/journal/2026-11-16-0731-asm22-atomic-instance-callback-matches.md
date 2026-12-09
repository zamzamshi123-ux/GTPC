# 2026-11-16: asm22, D3D9AtomicDefaultInstanceCallback matches; the other RW colouring drafts searched

**Done.** `D3D9AtomicDefaultInstanceCallback` (7578c0) matches rpworld.lib's nodeD3D9AtomicAllInOne.obj (= the exe).
In the lock loop's unmanaged arm, the SDK object writes `lockedSinceLastInst |= vertexStream->geometryFlags;` to
lockedSinceLastInst's own slot. Our `usageFlags = lockedSinceLastInst | ...` was wrong. The other three changes are
tagged FAKEMATCH (#2805): a volatile geometry read for `_rpD3D9AddDynamicGeometry` (rwcol2's requirement),
`startMorphTarget = endMorphTarget = 0;` in the clamp, and the stream count as an `if` guarding a `do`.

**Learned:** zsrv's sphook and frame-hook kits aren't on this machine, so I wrote a greedy search over volatile reads
(symptom 2026-11-16-0731). It compiles up to 24 renamed copies per VC6 run and scores each against the exe with
relocations masked. The first round on 7578c0 went from 257 to 27 lines, at the lockedSinceLastInst read, and the
asm there showed the store's slot.

**Not matched** (each draft keeps its code; numbers are disassembly lines off, ours/exe):
- 7c9680: volatile numStreams uses get to 265 from 375; the SDK keeps numStreams in memory with an edx piece after
  the arms, and no single read or store gives that.
- 7c90d0: 369 -> 254 with four volatile reads (resEntryHeader first); frame order still differs.
- 754e20: 433 -> 339 (beam of 3); meshHeader's register and the spill slot untouched.
- 75e5e0: no volatile read moves the ebx/ebp pair (vbSize, tv730, the second offset web).
- 759790: one volatile store of bestOffset gets 280 -> 205; the ?: is still hoisted.
- 763310: a grid of 184 + 46 + 240 arrangements of the arms. The best (73 lines from 148) has every bad version
  `goto badversion` except the right world arm's own RWERROR, plus `if (left) {} else goto fail;` in the left world
  arm, which stops VC6 sinking the left arms' store and test as the SDK object has. The pushes' rotation is still one
  turn short per arm.
- 8149e0: not run (frame layout; vc6frame2 showed it isn't a count lever).

**Next:** for 7c9680, the same reading as 7578c0: find which statement's slot the SDK's numStreams stores and loads use.
