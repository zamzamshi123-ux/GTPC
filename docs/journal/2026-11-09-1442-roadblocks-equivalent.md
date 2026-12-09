# 2026-11-09: CRoadBlocks::RegisterScriptRoadBlock and Init as equivalent (#54)

**Done:** `RegisterScriptRoadBlock` (460df0), a draft whose only difference was a long `je` where the short one reaches,
and `CRoadBlocks::Init` (461100), new from Android's source, are recorded with `--equivalent`; the crack moved both.
Android's `for` setting `InOrOut[]` to true compiles to the original's `rep stosd` / `stosb` of `0x01010101`, its
`ReadEndian`s are `CFileMgr::Read` here with byte counts, and `ClearScriptRoadBlocks` inlines. What's left is a 3-byte
`lea esp, [esp]` padding and junk after the `ret`. `bGenerateDynamicRoadBlocks`, `NumRoadBlocks` and `InOrOut` are
declared in `roadblocks.h`.

**Learned:** a plain compare (no `--equivalent`) reported a wrong reference at the loop after the padding, as the
offsets had shifted by four; `--equivalent`, which goes instruction by instruction, took it.

**Left:** the rest of #54, as before.
