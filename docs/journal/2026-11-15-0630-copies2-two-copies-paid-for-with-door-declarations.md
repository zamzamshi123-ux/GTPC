# 2026-11-15: 4c5930 and 6a0590 placed, paid for with Android's door.h declarations and copped.h's last pad (copies2)

**Done**
- Re-ran the inline-copy rescan (`helpers/chunkopen/bodyall2.py`) over `nearmiss/open-chunk-asm.txt` after a full build
  on main 274d00418 (#2587 in). Nothing new comes back in its own unit: every hit is another unit's object. 509860,
  509880 and 509890 are still not emitted by Camera.obj (their users are still drafts).
- 4c5930 `CModelInfo::PrintModelInfoStoreUsage()`: Android's declaration after `AddPedModel` and its empty body after
  `Initialise`.
- 6a0590 `CDoor::RetAxes()`: Android's body-less declaration in door.h, the body behind it in Automobile.cpp (#1304's
  form, FAKEMATCH #2103), and Automobile.cpp's five `orien[...]` writes read the axis through it.
- Paid for with DWARF-backed changes only: copped.h's alignment-only `_pad7c1` goes (-1 in Camera, PedGroup and train;
  the DWARF has nothing after `m_bIAmDriver`), and door.h gets Android's other two body-less CDoor declarations,
  `RetDoorAngVel()` (after `Open`) and `RetDoorState()` (after `RetAxes`), both in the DWARF. Net symbol change: Camera
  +3, Init_overlay +4, Stats +4, shopping +4, train +3, EventHandler +1, PedGroup 0, ControllerConfig 0.

**Windows** (`struct` pads after ModelInfo.h's `AddPedModel` line, run one at a time; the counts that match):

| unit | main 274d00418 | this branch |
|---|---|---|
| Camera (518500, 51a740) | 0-8 | 0-8 |
| Stats (55a780) | 0, 2, 4, 5, 8, 9, 10, 12 | 0, 1, 4, 5, 6, 8 |
| Init_overlay (5bd830) | 0, 1, 2, 4 | 0 |
| shopping (49b6a0) | 0, 3-12 | 0-12 |
| PedGroup (5f8180) | 0 | 0 |
| ControllerConfig, EventHandler, train | 0-12 | 0-12 |

So Init_overlay now has no room upward at that line, and Stats takes +1 but not +2 or +3.

**Learned**
- Placing the copies one at a time doesn't work: 4c5930's +1 fails Stats, shopping and PedGroup, and RetAxes's +1 fails
  Stats and shopping. Together with `_pad7c1` they leave only shopping at +2, which fails; Android's two other door.h
  declarations put Stats, shopping and Init_overlay all at +4, which is inside all three windows.
- Scanning each stub against its OWN unit's object (not only symbols with no row anywhere, as bodyall2.py does) finds
  5fec80: PedIntelligence.obj emits `CDecisionMaker::~CDecisionMaker` right in its slot, between ~CDecisionSimple
  (5fec70) and GetEventIndex (5fec90). But script.cpp already places that symbol at 4634c0, and the link fails with
  `multiple definition of ??1CDecisionMaker@@QAE@XZ`: the tools can't place the same inline in two units. Only the
  file-`static` duplicates (getCharPXPY, SetCompAlphaCB) are placed twice. 5fec80 stays in asm until the tools can do it.

**Next**
- 509860/509880/509890 still wait for their Camera.cpp users. Any later header symbol that Init_overlay.cpp reads after
  ModelInfo.h needs a -1 there first.
