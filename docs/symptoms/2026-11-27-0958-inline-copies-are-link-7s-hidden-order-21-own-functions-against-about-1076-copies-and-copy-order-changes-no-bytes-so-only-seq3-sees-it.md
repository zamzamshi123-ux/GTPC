# Inline copies are LINK 7's hidden order: 21 own functions against about 1,076 copies, and copy order changes no bytes, so only seq3 sees it

Family: tools

**Symptom:** #3750's count says how far the real LINK 7 link is from the original, and it's small: 21 of 11736 own
functions out of place in 14 of 473 objects on e7ada0d62, 18 in 12 after #4236 and #4237. But `build.py --link7`
still doesn't match, and `link7.py --compare` has the first `.text` byte off at 403d60 in Building.obj, an object with
no own function out of place. l7r (2026-11-27, no PR, #3736
[7211599194](https://github.com/Almamu/gtasa-pc-matching/issues/3736#issuecomment-7211599194)) measured it on
e7ada0d62:

| part | real objects (`--compare`) | `--emulate-order --compare` |
|-|-|-|
| `.text` | 89.82% of input bytes in place, first off at 403d60; 716 of 883 objects at the original's address; 1,668 drift points | 100%, 0 bytes differ |
| `.rdata` | 89.57%, first off at 858b10 | 100% |
| `.data` | 100% in place, 0x70e bytes differ (pointers into moved code) | 0 |
| SecuROM pass | 72 of 204 functions refused (their bytes call moved code) | 204 of 204 |
| library members | 402 of 402 in the original's order | the same |

**Try:** count the copies too. link7's count is only the own functions of each object. LINK also lays out each
object's inline copies (COMDATs) in the order cl wrote them, and those are most of the difference.

- **seq3** (zsrv's scratch `fm/l7r/s/seq3.py REAL.map EMU.map`) reads two LINK maps, the real link's and
  `--emulate-order`'s, which is the original byte for byte. For each object it counts the object's functions, own and
  copies, less the longest run that's in the original's address order. On e7ada0d62: **1,097 functions in 164 of 473
  objects**, link7's 21 own and about 1,076 copies. 150 of the 164 objects have no own function out of place.
  Building.obj is one of them: it emits CEntity's SetTypeBuilding and SetUsesCollision ahead of `??_H`, GetNumRefs
  and GetModelInfo, where the original has them the other way round (403d90/403da0 ahead of 403db0). The largest were
  Events 71 of 606, EventHandler 63 of 257, streaming 49 of 239, script10 29 of 108 and IplStore 29 of 104, and 50
  objects had just one.
- **Why no other gate sees it.** Copy order changes no bytes in any function. ld places every function by config's
  addresses, so build.py, try-func and check-relocation get the same exe whatever order cl writes. link7's own count
  leaves COMDATs out, and its COMDAT count only asks whether a copy comes from the original's object (0 of 16173 the
  whole time).
- **What can't stand in.** `/ORDER` (`--order-file`) refuses 483 static functions (LNK4037) and leaves 0.61% of
  `.text` in place. `--emulate-order` does it: it reorders each cl object's section table by config's addresses
  before LINK reads it, the same layout knowledge ld's script uses. In scratch, `link7.link(True)` and
  `check_matching()` give both exes, original 23343eaa... and patched 8bb916a8..., with SecuROM 204 of 204. So the
  switch to LINK 7 has two routes: emulate the order in the tools, or fix the 1,097 in the sources. That's the
  maintainer's call
  ([f21's checklist](../journal/2026-11-27-1000-f21-census-of-the-21-and-the-link-7-switch-checklist.md)).
- **Gate copy work on seq3.** Run `link7.py --compare` and `--emulate-order --compare`, keep both maps
  (build/link7/gta_sa.map after each), and run seq3 on them. Its `src_moved` is the copy-order count. Report it with
  `.text` bytes in place and `0001: N of 883 (M at the original's address)`, as aud96's gate for inline changes asks
  ([11-27-0612](2026-11-27-0612-a-called-empty-inline-is-never-byte-neutral-in-cl-13-as-it-leaves-a-copy-the-original-may-lack-so-gate-inline-changes-on-link7s-text-bytes-and-objects-at-address.md)).
  aud102's `pairreg.py` (scratch `fm/aud102/kit/`) also lists the adjacent copy pairs a change puts out of the
  original's order, which a falling seq3 total can hide.

The count since, in merge order: 1,097 (e7ada0d62) → 1,050 (#4234) → 1,045 (#4236 and #4237) → 1,002 (#4239) →
1,001 (#4240) → 986 in 159 objects (#4241; main f273a7c9a, measured fresh by doc63). seq3 also lists 28 in 4 objects
that aren't cl's (rpworld's d3dxvec2, amdmath, d3dxvec3 and d3dxfloat16), which the total leaves out. l7r's 21 were 7 the original's own
holds, 6 precompiled-header gaps, 3 unknown (uk3 has since shown they're the original's holds too), 3 the maintainer's
and 2 with no code. Kit: zsrv's scratch `fm/l7r/` (both maps, compare outputs, `s/seq3.py`).
