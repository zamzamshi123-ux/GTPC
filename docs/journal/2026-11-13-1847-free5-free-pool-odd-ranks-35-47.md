# 2026-11-13: free5, the free pool's odd ranks 35-47

**Done**
- `_rwD3D9NativeTextureRead` (4cd820, d3d9texdic.c under game flags) matches: the compressed branch's last two stores
  written in both arms (symptom 2026-11-13-1847) and `rasExt` taken before the level count in both branches that compute
  one. 1280 -> 0 bytes. No FAKEMATCH.
- `CStreaming::ConvertBufferToObject` (40c6b0): notes only. The edi/ebp swap is the allocator taking size (prio 138)
  before pStream (82); the original's registers need pStream first and size before tv512. The copy form
  `memInfo.length = ...; size = memInfo.length;` gives the original's `mov ebp, eax` but leaves tv512 (85) one ahead of
  pStream (84): 148 -> 120 normalised instructions, not kept.
- `someShittyCrash_afterCarBlownUp` (710310): notes only. pColData's range across GetMatrix/Invert has weight 6 and
  takes ebx, which pushes pEntity to ebp; in the original that range is in memory. Its frame has sub_70fae0's 12 extra
  bytes too.
- `MatFXMaterialStreamRead` (811410), `_rpD3D9SkinGeometryReinstance` (7c90d0) and `_rwD3D9DecompressDXT1` (81e720):
  the SDK's own objects have the original's instructions exactly, so they were only noted, as the brief's triage says.
- `_rpD3D9GenerateVertexShader` (75f0b0): looked at once #2308 had landed; its SDK object differs (361 of ~2100
  instructions) and ours is ~2150 normalised instructions off from the first allocation on. Unchanged.

**Learned**
- free4's sdkcmp.py (helpers/free4) reported false differences: it normalised `[eax + 2*eax]` and `[eax + eax*2]`
  differently and stopped disassembling the SDK object at its first `$L` label (a jump table). 811410, 7c90d0 and 81e720
  are identical to the SDK's code. A fixed comparison that takes the whole run up to the next global function and
  compares against the exe's bytes is in the free5 worktree at build/free5/py/sdkcmp2.py.
- The SDK objects are stamped 48 build 9044, the same VC6 the build uses for RenderWare, so "the SDK object matches the
  original" means the gap is in our source, not in a different compiler.

**Next**
- 811410, 7c90d0, 81e720 are worth working with the VC6 logs after all: the compiler is the same.
- 40c6b0: something that adds a reference to pStream (or drops one to the `ms_aInfoForModel[index]` CSE) on top of the
  copy form.
