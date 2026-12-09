# 2026-11-06: CAEStreamTransformer

**Done:** `Initialise` and `TransformBuffer` from `Game/Audio/AEStreamTransformer.cpp` (#117) match.

**Learned:** `Initialise` is simpler here than on Android, which has it as a workaround for LLVM (see `docs/symptoms/`).

**Decided:** three functions of the chunk stay in asm, and #117 stays open:

- `ZN20CAEStreamTransformerC2Ev`, `0x4DC190`: the constructor is inline, so `cl` only emits it where it's used, and nothing
  in the asm calls it.
- `nullsub_265` and `sub_4DC1B0`, next to it: no references either. They could be the destructor and something else, but
  nothing shows that, so they keep their placeholders.

Which source file those three came from is unconfirmed. They sit between `AECutsceneTrackManager` and `AEDataStream`.

**Next:** a chunk with virtual functions. This one looked like it had some because the search matched `virtualOffset`.
