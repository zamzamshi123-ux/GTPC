# 2026-11-23: dat, the data's layout under LINK 7.0 by input section group; the bone-name functions in AnimManagerData.cpp (#3736)

**Done:**
- `link7.py --compare` counts the data by LINK's input section group as well as by output section. LINK groups the
  input sections by name and lays each group out object by object (its map's list: `.idata$5`, `.rdata`, `.rdata$r`,
  `.xdata$x` ... in .rdata; `.CRT$X*`, `.data`, `.didat$5`, `.bss` in .data), so an object's `.data` and its `.bss`
  are two runs 0x3b9534 bytes of other objects apart, and counted together (output section 0004) an object with both
  never comes out "laid out as the original's" unless every object between them has the original's sizes. That was
  111 of the 113 objects 0004 reported. By group, the counts are `.rdata` 268 of 337, `.data` 216 of 218 and `.bss`
  239 of 241. `data_layout` writes build/link7/data-layout.txt: each object whose symbols aren't laid out, with each
  symbol where its shift from the original's address changes, and the displaced runs, the symbols the original has
  between another object's (in the original's address order, an object's runs but its longest).
- `ConvertBoneTag2BoneName` and `ConvertPedNode2BoneTag` (4d56f0, 4d58a0) go from AnimManager.cpp to the end of
  AnimManagerData.cpp, where Android has them. Their 32 strings (85ed68-85eea4) are right after AnimManagerData.cpp's
  own string COMDATs (85c728-85ed66), not after AnimManager.cpp's (85c6ec-85c724), and LINK keeps an object's `.rdata`
  COMDATs in one run, so the original's object that emitted them was AnimManagerData's. Their code is where that
  object's goes (right after AnimManager.cpp's, before CutsceneMgr.cpp's), so `.text` couldn't tell. Their rows
  (config/matched, config/data, config/labels, config/aliases, config/functions.csv) moved with them. No byte of the
  build changes.

`link7.py --compare`, origin/main 520f3321a / after:
- by output section: .rdata (0003) 272 of 347 / 273 of 347; .data (0004) 239 of 352 / 239 of 352; .text (0001)
  658 of 879 / 659 of 880 (AnimManagerData.cpp has code now);
- by input section group (new): `.rdata` 267 of 337 / 268 of 337; `.data` 216 of 218; `.bss` 239 of 241;
- cl's objects whose own functions come out in another order: 147 of 470, 845 out of place / 147, 843.

**The causes, by kind** (on 520f3321a; `--emulate-order`, which gives each object its sections in the original's
order, separates the first kind from the rest):
- *Section-table order* (47 of the 70 `.rdata` objects: in order with `--emulate-order`, out of it without). An
  object's string, `__real@` and vtable COMDATs come in the order cl emits them, after the function that first needs
  each, so they follow the function order: 40 of the 47 emit their own functions out of the original's order
  (Ped.cpp, PedIntelligence.cpp, Frontend.cpp, script.cpp ...). The other 7 have their own functions in order and
  their vtables or constants come with inline copies emitted in another order: ModelInfo.cpp emits
  CClumpModelInfo's and CPedModelInfo's constructors (and vtables) ahead of CAtomicModelInfo's, where the original has
  Atomic, DamageAtomic, LodAtomic, Time, LodTime, Clump, Weapon, Ped, the stores' order.
- *Data in another object* (displaced runs): AnimManager.cpp's bone names (fixed here); the GUID libraries' GUIDs,
  which the original has among game objects' (strmiids.lib's 385 between osw.cpp's AppClassName string and the rest of
  osw.cpp's strings at 874738; dxguid.lib's DirectPlay ones between carai.cpp and carctrl.cpp, its Direct3D 8 ones
  between Shadows.cpp and birds.cpp), which says those files defined them under `INITGUID`; UserTracks.cpp's 7
  `sa-utrax.dat` strings, after shguids' GUIDs; osw.cpp's AppClassName string, after protCheck.cpp's.
- *Data still in asm/*: TaskAttack.cpp's vtables, after asm/rdata/0086d9c0 (MakeAbortable's own 0.0225, docs/data-left.md),
  which LINK places as its own object after TaskAttack.cpp's; specialfx.cpp's `.data` around asm/data/008d5d88; Camera.cpp's
  `.rdata` (asm/rdata/00862f04).
- *Alignment phase*: an object whose shift changes by 4 at an 8-aligned item (a double, a 64-byte `.bss` object) with
  nothing else wrong: font.cpp, TxdLoad.cpp, PedFight.cpp, script11.cpp, cover.cpp's `.bss`. The sizes before it differ
  by 4 mod 8, so the cause is upstream, and it goes once that does.
- *LINK's own*: RenderWare's commons (`<common>`), which LINK lays out in another order than the original's.

**Learned:** see the symptom files of this entry.

**Gates:** all seven passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0).
