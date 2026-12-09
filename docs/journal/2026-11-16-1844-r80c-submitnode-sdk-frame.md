# 2026-11-16: rxD3D9SubmitNode against its SDK object (r80c)

**Done**
- Diffed rwcore.lib's nodeD3D9SubmitNoLight.obj against the exe at 80e270: identical but for relocations and the
  jump tables, so there are no PC changes to the SDK here. The earlier "about 21 masked off" was jump-table noise.
- `rxD3D9SubmitNode` (still a draft, 223 raw / 57 with registers and esp slots masked): the out-pointers are now
  one `lockedVertices` per path, the indexed one reused for the index-buffer lock, as the SDK object's frame shares
  them (docs/symptoms/2026-11-16-1844-...). Same counts.
- About 30 probes on the failure paths, the hr test, declaration order and scopes, the small path's loop and the
  entry loads are recorded in the draft's comment. Every failure form (constant arms, `goto`, `if (FAILED(hr))`
  blocks, the direct test) gives the same IL as the E_FAIL initialiser, so VC6 threads them identically.

**Learned**
- hr with no initialiser (not a usable form: the failure paths read an unset hr) gets 98 / 59 / 28, with the whole
  unindexed path exact but for slots: the colouring the SDK object has is the one the UNthreaded CFG gets.

**Next**
- What in the SDK's IL lets the threaded CFG colour like the unthreaded one: the small path's vertices pieces (esi
  there, where the SDK object reloads vertices every trip and keeps primCount in esi) are the first place to look.
