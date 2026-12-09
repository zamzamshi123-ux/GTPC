# 2026-11-27: #3751 (cpo2) census of the 694 copies out of order by today's rules, and three backed moves

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone, so every
inline copy and own function has to come out in the original's order under LINK 7.0. Take a fresh census of what's
left on main (694 copies after #4263, 18 own functions) with today's rules, give every copy a cause and a holder, flag
what no rule explains, fix the biggest unclaimed causes with backed changes, and list what needs the maintainer.

**Answer:**
- The census is below, with each cause's holder. Of the 694, about 450 are held by a live claim, a precompiled-header
  bound or Camera's room. About 240 are unclaimed, and they're diffuse: no unclaimed cause has more than 12 copies in
  one unit outside streaming.obj, whose 30 follow its stubs.
- **Landed (three moves, same bytes):** copies out of order **694 → 689**, own functions 18 = 18, LINK 7 image
  **378,894 → 378,636** bytes differ (compact) and 375,387 → 374,851 (patched).
  - On 87a1aff91 (with stb2's #4264): 684 → 679, image 378,739 → 378,481 / 375,232 → 374,696.
  - **With main 37fee43c1 merged in (inc's #4265, zsrv's hld #4266): 648 → 643**, own 18 = 18, LINK 7 image
    309,691 → **309,433** (compact) and 306,276 → 305,740 (patched), `.bss` order the same in all 473 objects.
  - **script.cpp: CMissionCleanup's constructor at libGTASA's place**, ahead of Init (script.cpp:370 and :379 in the
    DWARF, and Android's order). It calls Init, which is then defined after it, so it waits a pass and comes out at
    4652b0 as the original's does, after the copies DoFadeScrewUpCheck's pass gives. script 45 → 43. The other three
    there ride with nullsub_238's place (a stub, stb2's list).
  - **AEAudioHardware.h: `~CAEAudioHardware() {}` in the class**, right after the constructor. libGTASA's DWARF
    declares it there (AEAudioHardware.h:251-252, not artificial) and Android's header has this body. The copy then
    comes out where the header is parsed, after AETrackLoader.h's, as the original's 4d83a0 does
    (AEAudioHardwarePC 1 → 0, AESoundManager 18 → 17). The header's only count-fragile readers are
    AEPedSpeechAudioEntity.cpp and AEPoliceScannerAudioEntity.cpp, and the build matches.
  - **PedAttractor.obj's three `std::_Ptr_cat` copies named in cl's emission order** (std's rule, docs/symptoms
    2026-11-27-1700-*): the three are byte-identical with no relocations, and nothing refers to them by name, so the original's 5e9f10-5e9f30 go to our names in our order. PedAttractor 8 → 7.

## Method (scratch `~/.cache/gtasa-maintainer/cpo2/`)

- `seq2.py` (cpo's) on the build, then `cen.py`, which takes each object's moved copies (own functions weighted 1000)
  through today's rules in order:
  1. **twin**: identical 16-byte slots; renaming them in emission order (std's `idgrp.py` is the exact test, with
     relocations masked and referenced names excluded: only PedAttractor's are real);
  2. **stub** and **held**: copies that only follow an own function's place (an unweighted run against the
     own-anchored one), split by whether the own function is a ≤16-byte stub (stb) or has code (hld);
  3. the rest, with those own functions taken out, cut into runs (`blocks.py`) and classified as cpo's
     `classify.kind` does (tpl, imp, pch, vt, vtg, own) and by where they land (x-own: across own functions, a hold in
     one build; same-hdr: order inside one header; x-hdr: include or parse order).
- `owners.py` assigns each row to the claim holding its unit or header (#3750/#3751 comments up to 15:00Z).
- `libord.sh UNIT...`: each unclaimed unit compiled with every definition that has a libGTASA line in libGTASA's
  order (hld's `defcmp.py --write`). Nothing beyond the one-copy gains in cheat and fluff came of it; Collision,
  Automobile, Game, specialfx and AEAudioHardwarePC moved own functions that way.

## The census (main abcba6356, 694 copies; the split counts 701, as 7 copies are in two rows)

| cause | copies (runs) | biggest objects | held by |
|-|-|-|-|
| include or parse order between own headers | 207 (162) | streaming 30, EventHandler 24, Events 22, carctrl 18, carai 8 | inc 50 (Events.h, Vehicle.h's line); ehs/inc 24 (EventHandler); zsrv's hld 9; **unclaimed 120**: streaming 30 (follows its stubs), carctrl 12 and carai 8 (inc: every candidate failed), Init_overlay 5, PedIntelligence 5, script9 4, AnimBlendUpdate 4, Ped 4 |
| precompiled copies (merge offset, across own functions) | 141 (104) | IplStore 17, streaming 11, AnimManager 14, entryexits 7, script10 7, Camera 7 | **maintainer**: the original's precompiled.h order |
| stubs at header places | 102 (8) | streaming 38, script 33, Main 16, Frontend 8 | stb2's #4264 (Frontend); the rest are precompiled (Main 16, script 4633d0, tag 2, streaming's nullsub_212 and EmptyStreamingFunction1) or unnamed (stb2's list) |
| holds: own copies across own functions | 67 (55) | EventHandler 13, Pad 7, AudioEngine 5, watercannon 4 | zsrv's hld 19, ehs 13, Camera 2; **unclaimed 31**, 1-3 each (AEDataStream, osw, cheat, script12, Init_overlay, savegame, GrassRenderer) |
| held functions with code | 45 (10) | AESoundManager 16, Entity 6, script 5, AnimBlendNode 5, QuadTree 4 | zsrv's hld 34, Camera 3; **script 5: this PR** |
| templates | 40 (33) | IplStore 5, PedAttractor 5, Game 4, entryexits 3, OctTree 3 | Pool.h's rounds need the whole DWARF layout (+30 symbols, tpl); Game's 4 are most likely misnamed stubs (stb2) |
| vtable groups | 36 (7) | EventHandler 27, TaskCollisionResponse 4, PedGroup 3 | ehs/inc (EventHandler); **unclaimed**: TaskCollisionResponse (lp2's include lead), PedGroup (-4..+1) |
| implicit members | 25 (24) | Collision 3, Ped 3, Placeable 2 | sml's title, not its files; **unclaimed** in practice |
| single virtuals | 17 (19) | Bike 4, TaskPartner 4, Automobile 3, PedIntelligence 3 | sml (Bike, Automobile, Vehicle); **unclaimed**: TaskPartner 4, Bmx 2, PedIntelligence's Events.h destructors 3 |
| order inside one header | 14 (11) | pathfind 3, Main 2 | sml (pathfind); unclaimed 9, one each |
| identical copies misnamed | 1 | PedAttractor | **this PR** |

## Not explained by today's rules

- **TaskPartner.obj's four GetTaskType copies** (Deal, Greet, Chat, Shove, 681df0-681e20). The original has them
  first in the object, ahead of every other copy, though their classes' constructors are out of line and nothing calls
  them by name. Ours come with each vtable, after the constructor.
- **Collision.obj's CColBox() at 4119c0**, among the precompiled copies at the head. ColBox.h has no constructor
  (Android's neither), so cl writes the implicit one late, at its first user. Something in the original's head
  region constructed a CColBox.
- **Ped.obj's `~CAEPedWeaponAudioEntity`** is explained: libGTASA's DWARF declares it (AEPedWeaponAudioEntity.h:46,
  not artificial) and Android has `~CAEPedWeaponAudioEntity() {}`. But the body costs Camera, Stats and PedGroup:
  with it the build stopped matching, 16 bytes in Camera.obj's, Stats.obj's and PedGroup.obj's
  count-fragile functions. Not landed; it's on the list for the
  maintainer.
- AEVorbisDecoder's and AEWMADecoder's `??_G`, and Game.obj's four `std::allocator<const CTask *>` copies: stb2's
  notes (2026-11-27-1540-*) stand.

## For the maintainer

1. **The precompiled header's order:** 141 copies, plus the precompiled stubs (Main 16, script's GetDebugTimer 1 run,
   tag 2, streaming 2 runs). Each change shifts every `/Yu` unit.
2. **Pool.h's whole DWARF layout** for cl's template rounds: about 14 copies (entryexits, OctTree, ColStore, stuntjump,
   Pools, Object, Task), at +30 symbols game-wide (tpl).
3. **Backed header inlines that cost the narrow windows:** `~CAEPedWeaponAudioEntity() {}` (Ped.h's readers, incl.
   Camera.cpp, Stats.cpp and PedGroup.cpp) needs a backed payment in those units.
4. **streaming.obj** (38 + 30): its whole head region follows four stubs, two of them precompiled. It waits on 1.

Gates (on 37fee43c1 + this): build.py `matches` (original 23343eaae1b8ec10, patched as config), try-func --all 0
failed, `--nonmatching --link-only` built, check-relocation 0 bytes with no pointer, `link7.py --nonmatching --check` 0,
gen-ide --check 0, check-build-tools 0 problems.
