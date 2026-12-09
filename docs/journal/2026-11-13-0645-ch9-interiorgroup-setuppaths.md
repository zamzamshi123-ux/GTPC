# 2026-11-13: InteriorGroup_c::SetupPaths matches (ch9)

**Done.** `InteriorGroup_c::SetupPaths` (595590, 4176 bytes, #191) matches. The draft was 10 bytes short with `this`
and `node - 1` in each other's registers. Three reads of the asm: the side doors' links are tested `!= -1`, each
door's node is noted ahead of the door address being set (all four doors), and the squared distance of the last loop
isn't `RwV3dDotProduct`'s bracketed sum.

**Learned.** docs/symptoms/2026-11-13-0645-*: a store between a `test` and its `jcc` places a statement ahead of the
`if`, and that order, not any declaration, was what the register allocation followed.

**Decided.** The written-out sum is tagged FAKEMATCH #2159, as Android has the macro and nothing says what the
original called.

**Next.** #2159.
