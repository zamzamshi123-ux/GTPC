# 2026-11-16: RenderStoredShadows' corner-0 term order measured (x70)

**Done**: `CShadows::RenderStoredShadows` (70a960) is still a draft (750 bytes, 40 masked). Its corner-0 V term order was
traced with ida/pool's sym/free hooks, and a form that gives the original's order was found and measured. Only the draft's
comment changes.

**Learned**:
- The y/z members of corner 0's `$T`s are made in C2's late split pass, as copy pairs (6 `$T`s with y and z per dot
  product). The first dot-product statement takes the lower numbers, whichever of U and V it is. A member's number is the
  number of live locals-class symbols plus its place in the pass, so reordering statements, swapping DotProduct's
  arguments or moving the setters leaves the numbers where they are.
- Shifting every locals-class number by one ahead of the corners doesn't touch the main pass. A named float local in
  corner 0 gives +1 everywhere and stays at 750 bytes / 40 masked. The CVector local's 1551 bytes came from its frame
  (`sub esp, 0xf8`).
- Two fewer such symbols give the original's V order. Declaring MaxDeltaX/MaxDeltaY once and assigning them in both passes
  does this: V's y members go to 1370/1362, 1370 + 2 * 1362 = 4094 and rank fff0, above x's c190, and every other dot
  product keeps its order. The result is 733 bytes, 38 masked. libGTASA's DWARF declares both inside the RenderShadowNum
  block, so this form is invented. It isn't applied.
- What's left is scheduler region 51. The original issues the RGBA's last `or edx, ecx` before U's `fstp [edi+28]`. Ours
  issues it a cycle later, because U's assignment `#615` takes the integer unit's slot in that cycle. In the simulator,
  the region gives the original's order without the `#615` between `+ 1.0f` and `* 0.5f` (splitting U into two
  statements keeps it), or with one more `#615` before the fstp. In a real build, an extra bracket round U opens a pool
  (x members +32) and moves the region's end, which gives 42 masked.

**Next**: a form that drops U's inner `#615` (or adds one before the fstp) without opening a pool, on top of a -2 shift
the DWARF can back. Scripts: `~/.cache/gtasa-pc/helpers/x70/` (run.py: logging compile ranks + bytes + masked per variant; rs.py:
region-51 simulator probes).
