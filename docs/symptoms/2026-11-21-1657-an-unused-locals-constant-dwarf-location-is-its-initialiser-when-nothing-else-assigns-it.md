# An unused local's constant DWARF location is its initialiser when nothing else assigns it

Family: locals

**Symptom:** libGTASA's DWARF has a local that our text lacks or declares without a value, and that PC's code never
reads. Its location is a constant: a `DW_AT_const_value`, or a location list whose one entry is
`DW_OP_constu <k>, DW_OP_stack_value` over the whole body, or from a point onwards. Android's text either
initialises it or never assigns it at all.

**Try:** declare it with that constant as its initialiser, at its DWARF line. An unused local costs nothing under cl
13 outside the count-fragile units
([11-20-1321](2026-11-20-1321-unused-plain-locals-are-byte-neutral-except-in-camera-cpp-where-a-declaration-moves-other-functions.md)),
and the constant is the only value it ever held. lds8 (#3709) and nol5 (#3714) declared these, each the same bytes:

| function | local | DWARF | ours |
| --- | --- | --- | --- |
| CWaterLevel::RenderBoatWakes | `float fade = 1.0f;` | 4619, `DW_OP_constu 0x3f800000` | WaterLevel.cpp:2803 |
| CStreaming::Update | `bool bOnSubway = false;` | 632, const 0 | streaming.cpp:325 |
| Interior_c::Lounge_AddChairInfo | `float offset = 1.0f;` | 433, const 1.0f | InteriorLounge.cpp:282 |
| CPopulation::PopulateInterior | `float PedMult = 0.0f;` | const 0 from the first instruction to the end | Population.cpp:1995 |
| CAutomobile::ProcessBuoyancy | `float fTemp = 0.0f;`, `float radius = 0.0f;` | 4815/4816, const 0 from just after the 4812 colour, before the loop | Automobile.cpp:3623-3624 |
| CQuadTreeNode::FindSector | `Int32 ChildIndex = -1;` | 311, const -1, after `bTop` | QuadTree.cpp:204 |

FindSector's local is used, but only by the depth-0 test's return, and that `return ChildIndex` is Android's text: the
rows can't tell it from `return -1` (aud17, #3717, and
[11-21-1657](2026-11-21-1657-when-a-form-rests-on-androids-text-git-log-l-it-name-the-commit-and-say-when-the-rows-cant-decide.md)).

Where Android's text *does* assign the local later and never reads it, the constant is the value it was set to, not
an initialiser. An unused bool with const 1 that Android sets to true was declared with no initialiser
([11-20-0306](2026-11-20-0306-an-unused-bool-the-dwarf-gives-const-1-was-declared-without-an-initialiser.md)). A
location list with two entries, `=0 =1`, is an initialiser and a later store
([11-20-0306](2026-11-20-0306-a-constant-range-that-starts-after-the-declarations-with-a-line-0-row-is-a-statement-not-initialisers.md)).
So check Android's text for stores before you use the constant as the initialiser. nol5's scan of all 9443 mapped
functions found the last six (`~/.cache/gtasa-pc/fm/nol5/kit/chk.py`, rule a). It also hit CProjectileInfo::Update's
`fx`/`fy`/`fz`, whose constants were already tried under the #2820 tag.

nol6 (#3814) found 216 more by scanning for locals our text lacks entirely, not only those it declares without a
value, and declared 59 of them; one in 60 tries moved the bytes
([11-22-1543](2026-11-22-1543-a-dwarf-local-with-a-constant-that-our-text-lacks-entirely-is-byte-neutral-almost-always-so-sort-a-scans-hits-by-androids-use-count.md)).

**A list of empty 0 ranges, each followed by 1, isn't an initialiser (aud24, #3826).** CAEPedAudioEntity::
HandleFootstepEvent's unused `Bool8 bLoadNewBank` (DWARF 574) has twelve entries, six pairs like
`[0x39875e, 0x39875e): constu 0` then `[0x39875e, 0x3987fa): constu 1`. Nothing covers the function's start, and each
0 range is empty, at the start of one of mobile's six bank-loading branches, where 1 replaces it at once. That shows a
FALSE value reaching those branches, not where it was set, and Android's text never assigns it. nol6 had read the first
entry as the initialiser; aud24 kept the declaration and reworded the note (AEPedAudioEntity.cpp:272-275). Read a
list's address ranges, not only its values, before taking its first constant as an initialiser, and drop a list with
two values over real ranges altogether: that's a live variable
([11-22-1543](2026-11-22-1543-a-dwarf-local-with-a-constant-that-our-text-lacks-entirely-is-byte-neutral-almost-always-so-sort-a-scans-hits-by-androids-use-count.md)).

**A used local's leading 0 range is an initialiser too (aud25, #3837).** The rule isn't only for unused locals. If a
local's location list opens with a constant range that starts before its first assignment, from its declaration's
first instruction up to the first real value, the constant is an initialiser, even when Android's text has none.
`CPopulation::TestSafeForRealObject`'s `nNoOfCollisions` (DWARF 1121) is const 0 over [4cead6, 4cebfa), from line
1122's first instruction until ProcessColModels' result lands in R0. The local was then a register (R0). nol7 (#3823)
had declared it with no initialiser, and aud25 wrote `int32 nNoOfCollisions = 0;` (Population.cpp:700), same bytes
in a whole-file try-func. This is the opposite of aud24's case above, whose 0 ranges are empty and start at
branches, not at the declaration.
