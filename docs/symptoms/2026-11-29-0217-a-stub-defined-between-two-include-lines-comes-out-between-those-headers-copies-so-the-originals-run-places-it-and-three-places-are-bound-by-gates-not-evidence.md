# A stub defined between two include lines comes out between those headers' copies, so the original's run places it, and three places are bound by gates, not evidence

Family: calls

**Symptom:** an object's copies out of order cluster round its empty functions (`ret`, ≤ 16 bytes): our stubs come out
after every header copy, while the original has them inside the header runs. Before #4345 (on d0254d5ce), streaming.obj had
77 rows on the census (cen6), script.obj 32 and tag.obj 2, almost all of them following nullsub_212, EmptyStreamingFunction1-3,
nullsub_236/237 and EmptyTagFunction.

**Try:** cl 13 writes a function where its body is parsed, so define each stub between the include lines where the
original's copy run puts it. It's an order fitted to the original's layout, untagged with a comment (the 12:43Z ruling,
[11-28-1540](2026-11-28-1540-since-the-12-43z-ruling-an-include-line-placed-by-the-originals-copy-run-goes-in-untagged-with-a-comment-and-libgtasas-file-tables-cant-place-one.md)).
The maintainer's wp2 measured it first (#3751
[7243849280](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243849280): census 324 → 253), and
zsrv's wp2 landed it with the full gates as #4345. On main:

- src/Game/Renderer/streaming.cpp:20-58: 20 own headers in the original's head-run order (406c90-407410), each with its
  first copy's address, ColModel.h a new line for GetBoundRadius (406d40);
- nullsub_212 after ModelInfo.h (:23-27), EmptyStreamingFunction1 after script.h (:34-35), 2 and 3 after
  TimeModelInfo.h (:48, :52);
- src/Game/Control/script.cpp: nullsub_236 right after PedIntelligence.h (:51-57) and nullsub_237 ahead of TaskBasic.h
  (:71-77);
- src/Game/Control/tag.cpp:13: EmptyTagFunction ahead of AtomicModelInfo.h (:16), tag.obj's first function (49cc10).

aud137 (#3750 [7246303836](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7246303836)) graded all 20
include lines copies-only and the seven stubs a fitted order: each is a `ret` in the original (406cd0, 407140, 407340,
407350, 4634f0, 463530, 49cc10). On the maintainer's metric, #4345 took the census **317 → 259, 58 of the maintainer's
71**. The 13 left are exactly three places where a gate decides, not the evidence (one-line trials on #4345's tree):

| trial | census | what it costs |
|-|-|-|
| t1: nullsub_212 at the file's top, the original's place | 248 (streaming 31, the maintainer's figure) | `.text` in place -57 bytes, image +62, one pair fixed and one regressed (`_sqrtf` → nullsub_212) |
| t2: t1, and RequestTxd ahead of EmptyStreamingFunction1 | 247 | -97 bytes, image +111, SetCdImage → RequestTxd regressed (it reverses #4340's pair) |
| s1: nullsub_237 alone, 236 left after the includes | script 10 (the maintainer's) | own 10 → 11: the two stubs swap |

At the top, nullsub_212 is in the original's place, but Timer.h's and FileMgr.h's precompiled copies come first in ours,
so it shifts GetMatrix and three CBaseModelInfo copies off 406dc0-406df0. Whether that place is right is a choice of
metric (the census against bytes in place), so it's the maintainer's. script's nullsub_238 doesn't move at any of 81
include positions.

The same move works elsewhere: the maintainer's wp5 (#4350) placed Frontend's EmptyFrontendFunction2 (572e90) ahead of
GenericGameStorage.h, hud's IsInRange10To15 (588800) ahead of user.h and StencilShadows' nullsub_449 (70f9a0) ahead of
AreStencilShadowsEnabled
([wp5's journal](../journal/2026-11-29-0015-wp5-holds-by-definition-order-placeable-in-libgtasas-hold-three-stubs-and-loadmonitor-h-at-the-originals-places.md)).

**What it doesn't settle:** the names. wp2's list (#3751
[7245242261](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7245242261)) has no backed name for six
of the seven. tag's 49cc10 has one DWARF candidate, `CTagManager::CreateTagPipeline()` (libGTASA's tag.h:56, a
declaration with no code), and tag.h is precompiled, so it's the maintainer's. On 4c3f07902 (doc73), 33 of
streaming.obj's 42 census rows are still classed by the stubs (`fol-stub` 22, `stub-x` 11), measured before rqb's
RequestAnimations change (#4349) lands.
