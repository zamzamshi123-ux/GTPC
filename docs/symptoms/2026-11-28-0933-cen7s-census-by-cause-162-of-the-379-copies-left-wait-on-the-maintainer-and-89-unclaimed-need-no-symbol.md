# cen7's census by cause: 162 of the 379 copies left wait on the maintainer, and 89 unclaimed need no symbol

Family: tools

**Symptom:** after a night of include and hold PRs, seq3 is down, but it doesn't say which causes are left, which of
them wait on a decision, and which a new pass could take. [doc65's census file](2026-11-27-1648-count-the-copies-left-by-cause-and-by-owner-so-the-unclaimed-causes-and-the-next-leads-show.md)
gives the method.

**Try:** run the census again on the latest main and read the BLOCKED column first. cen7 ran cen5's `cen5.py` on
0427f2780, which has #4314 (#3750
[7236143111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7236143111)). The census anchors
each object's own functions, so it counts **379**, where seq3 counts 326. cen6 had 596.

| cause | cen6 → cen7 | blocked | unclaimed |
|-|-|-|-|
| stubs at header places | 185 → 121 | 79: streaming 77 (precompiled stubs, pcho's C2), 2 others | 42, all needing symbols (script 29: nullsub_236-238) |
| precompiled copies | 138 → 123 | 40: IplStore 18, AnimManager 11, carctrl 6, pathfind 4, streaming 1 (uil2 found no cause in the unit) | 83, the units' own IL: entryexits 7, script10 5, Camera 5, ... |
| include order | 111 → 50 | 23: carctrl 11, Ped 4, AnimBlendUpdate 3, carai 2, AudioEngine 2, PedGroup 1 | 27: PedIntelligence 7, ... |
| holds | 70 → 36 | 7: QuadTree 4, MemoryMgr 3 | 29: AudioEngine 5, Camera 3, hud 3, ... |
| order inside one header | 13 → 12 | | 12 |
| templates | 34 → 10 | 7: Game 4, MemoryMgr 3 | 3, needing symbols |
| .cpp-local or SDK | 9 → 9 | | 9 |
| implicit members | 15 → 8 | 4 | 4 |
| vtable groups | 18 → 7 | | 7: TaskCollisionResponse 4, PedGroup 3 |
| single virtuals | 3 → 3 | Bmx 2 ("would be invented", cpx) | 1 |
| **total** | 596 → **379** | **162** | **217** |

- **Blocked:** most of the 162 wait on one maintainer call, pcho's C1 and C2 (#3751
  [7233864035](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7233864035)). C1 asks whether
  weather.h's -166 can be paid another way. C2 asks whether streaming.cpp's 6 Streaming.h statics may give up the
  original's `.bss` order. Together they cover streaming's 77, the 40 precompiled copies, and the carctrl, Ped,
  AnimBlendUpdate, weather and AEStaticChannel rows.
- **Unclaimed, no symbol needed: 89.** That's holds 29, include order 27, one header's order 12, .cpp-local 9,
  vtable groups 7, implicit members 4 and a virtual 1. cen6 had 231.

Two passes took their share the same morning:

- inc4's #4315 took 8 of the include rows (PedIntelligence 7 → 2, script 11 → 10, Main and PedAttractor 1 → 0).
- hld3's #4316 took 1 hold and gave a cause for each of the other 27
  ([the hold file](2026-11-28-0933-a-same-bytes-form-that-only-moves-a-hold-is-a-steering-choice-not-the-case-where-pcs-bytes-accept-only-one-form.md)).

seq3 on main cd9f04a8d is **317** (doc69, fresh). The rest of the unclaimed include rows are listed in inc4's
`fm/inc4/search-cpp.txt`. Most of them hold own functions, touch `.bss`, or are reached only through headers.

What else waits on the maintainer (sum10, #3296
[7236231094](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7236231094)):

- q6 (removals of members the DWARF declares);
- aud124's question on count-chosen include positions
  ([the include-block file](2026-11-28-0933-an-include-block-placed-by-a-count-sweep-is-honest-but-not-evidence-of-the-originals-place-so-whether-it-is-steering-is-the-maintainers-call.md));
- own17's D1 and D2, which would take own 16 → 14.
