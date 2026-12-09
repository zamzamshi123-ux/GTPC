# 2026-11-15: idalayout, how cl 13 orders the blocks at `order regs`

**Done**
- Read the rule in C2.DLL (symptom 2026-11-15-0209-*): the front end's source order, then a reverse postorder of a
  depth-first walk that takes a conditional jump's target before its fall-through (`1070c355`, relinked by
  `10735cd3`, the exit last), then the loop pass (`1070ce76`: blocks that leave a loop moved out after it, loops
  rotated). Threading and register allocation's edge blocks move nothing.
- Checked with tuple and successor-list dumps hooked between the optimiser's passes: the order after `10735cd3` is the
  reverse postorder of the logged successor lists in all 1026 functions of WaterLevel.cpp, Automobile.cpp, Radar.cpp
  and Ped.cpp; nothing moves a block between the optimiser's end and `order regs` in any of them; small cases for
  `||`, `&&`, `for`, `while`, `break`/`return` inside loops, jump tables and compare-chain switches (default first,
  last or in the middle) came out as predicted.
- 6ed9a0 `CWaterLevel::RenderBoatWakes`: no block order can put the call after the latches (the call's block only
  leads to the inner latch), so the original's fWaveZ had two references: the ignored width argument is the DWARF's
  unused `fTimeWidthMult`, which shares fWaveZ's slot (symptom 2026-11-15-0211-*). The frame matches now; one x87
  `fstp; fld` against `fst` is left.

**Next**
- 6ed9a0: the `fst` of vec2dDirB.y is the x87 allocator's (ida/x87 notes): find what makes the stored y a stack range
  in the original.
- 4e6550 `AddSayEvent`'s `if (A || B) return -1;` (line 144) is laid out after the rest at `order regs`, as the rule
  says; its draft is about where the saves go, which this doesn't settle.
- Kit (dump.py: tuple and successor dumps at any call site; rpo.py, moved.py, succ.py checks):
  /home/owner/.cache/gtasa-pc/ida/layout/kit/, notes in /home/owner/.cache/gtasa-pc/ida/layout/NOTES.md.
