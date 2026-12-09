# The merged order predictor gets 318 units exact, and its search of every backed definition order finds one gain, which a count window blocks

Family: tools

**Symptom:** a unit's copies or own functions are out of the original's order, and you want to know offline whether
some backed order of its `.cpp` functions (libGTASA's definition lines, or Android's `.cpp`) would put them in place,
before building anything. One scratch compile per guess doesn't scale to 368 units.

**Try:** pred3's merged predictor (#3750
[7251980590](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251980590), the fleet note on #3751
[7251980812](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251980812); zsrv's scratch
`fm/pred3/kit`). It's imp2's sim2 (G1-G7, per-unit `.pch`, generated copies scored;
[the generated-member file](2026-11-29-0628-a-compiler-generated-member-is-written-after-the-declaration-holding-its-first-user-h-is-one-helper-per-unit-and-a-call-to-a-held-inline-holds-its-caller-even-uninlined.md))
with vtx's vtable groups (`--vt`;
[the vtable group file](2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md)).
`lib3.py` is the core, `sim3.py` the command line:

```sh
# IL of every cl 13 unit (il-dump --keep), then the two LINK 7 maps of the same tree
python3 sim3.py KDIR REAL.map EMU.map [--unit STEM] [--novt] [--seq] [--json OUT] [-q]
# KDIR: fm/pred3/k (cbb43827c); maps: fm/pred3/l7/base/{real,emu}.map (link7.py --compare / --emulate-order --compare)
# env MAINPCH, EMPTYPCH, MATHSPCH: the three /O2 .pch files; UNITS: fm/pred3/units.txt (unit, YU/YC/NO); OBJDIR: build/src
```

It prints, per unit, the predicted order against ours and against the original (n minus the longest run in order),
own functions apart; `--seq` prints the predicted sequence with each wait's reason. On all 368 units of cbb43827c
(25,781 copies and own functions):

| | predicted vs ours | predicted vs the original | units exact on ours | on the original |
|-|-|-|-|-|
| sim2 | 1,335 | 808 | 287 | 269 |
| sim3 (`--vt`) | **302** | **281** | **318** | **290** |

For scale, ours against the original is 159 copies and 4 own. The top 15 units hold 219 of the 302 (PedAttractor 23,
TaskCar 21, EventHandler 19, TaskSeekEntity 18). Three get worse with `--vt`, ModelInfo the most (0 → 10: vt.py finds
no vtable store in `??1CBaseModelInfo` and misses the base's anchor).

**The search** (`search.py KDIR REAL EMU [--unit ST ...] [--json OUT]`, libGTASA's definition sites in
`fm/pred3/dw/defs.tsv`, theirs, armv7). Each of the unit's own `.cpp` functions owns its IL span up to the next one's
key, and the spans are permuted offline. The candidates are libGTASA's whole order (D), single moves toward it (d),
Android's whole order (A) and single moves toward it (a). Over 342 units that's **1,513** distinct candidates:

- predicted copies better in **1**, the same in 385, worse in 1,127; own rises in 1,121;
- D differs from ours in 112 units: neutral in 68, worse in 44 (Vehicle -87 copies and -55 own, Camera -18/-17,
  ModelInfo -13). Where libGTASA's line order differs from ours, PC's is already the original's (own is 4), so the
  backed definition-order levers are used up.

**The one gain is count-blocked.** CCam::Process_SpecialFixedForSyphon (src/Game/Core/Camera.cpp:778) after
IsTimeToExitThisDWCineyCamMode (:8618), as libGTASA's lines have it (theirs: Camera.cpp:19261 between :18829 and
:19695): predicted copies 7 → 6, and a real scratch compile (`kit/uc.py`, the unit's flags and `.pch`) gives
Camera.obj out 9 → 8. But build.py no longer matches: `51b850 ZN4CCam19Process_DW_BirdyCamEb: 687 bytes`. The move
takes Syphon's body symbols from ahead of Process_DW_BirdyCam (:7922) to after it, past its count window. Sweeping
every place for Syphon with the predictor (`kit/campos.py`), 29 of 219 put the copy in place, all at index 190 or
later, and Process_DW_BirdyCam is index 184. So no placement fixes the copy without a count payment, the same window
that blocked dfp's t1.

So put the count windows into the search: a candidate that carries a body past a count-fragile function's key is a
payment, and should be rejected before anything is built. Include moves need a file-attributed IL model, which
[pred4 built next](2026-11-29-1046-libclang-tags-each-il-body-with-its-include-piece-so-the-predictor-searches-include-moves-and-finds-8-copies-only-ones-in-25234.md).

**Superseded as the best model by sim4** (res, round 9): six vtable-group rules take it to 116 against ours and 204
against the original, with the same search verdicts
([the sim4 file](2026-11-29-1813-an-implicit-virtual-destructor-nothing-else-refers-to-is-written-right-after-g-and-a-waiting-anchor-brings-its-whole-group-so-sim4-predicts-our-order-but-for-116-of-25780.md)).
