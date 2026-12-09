# 2026-11-16: asm12, the even list's five SecuROM-rewritten drafts, and Resolutions' mask

**Done:** checked what SecuROM changed in 72cae0, 5f1fa0, 4c4570, 63e990 and 4629e0, and tried more readers for
745920's dead-block mask. Nothing matched; notes in the six drafts.

- **The five rewritten drafts are patched, not moved.** config/rewritten.csv gives each one range of one instruction,
  and the cracked exe has a `jmp` (or `nop; jmp`) to SecuROM's stub there: 72caf4 `mov byte ptr [esp+38h], 0`, 5f1fa0
  `sub esp, 84h`, 4c4570 `sub esp, 0BCh`, 63f8a8 `push 516h`, 462aa6 `mov eax, [0A43580h]`. Our base has those
  instructions back, and every draft already compiles to them. In a patched function nothing else is SecuROM's
  (2026-11-14-2207's table: 661 patched functions match byte for byte), so none of the drafts' differences is the
  protection's: there's no base/index swap, `[esp+0]`, `38 /r`, `66 83` or padding to allow for, `--equivalent` can't
  take any of them, and `dual` needs the cl 13 side first. Sequence diffs (relocations masked): 72cae0 17
  instructions, 5f1fa0 39, 4c4570 68, 63e990 68 bytes (register turns), 4629e0 161. They're ordinary drafts.
- Two older notes were wrong about that, and are corrected in place: 5f1fa0's two SIB swaps (5f2213, 5f230d) were put
  down to SecuROM (x8g), and 4c4570 said it would be `--equivalent` once the rest matched; it would be a plain accept.
  `4c4570`'s `mov [esp+0], ecx` and the loops' `lea ecx, [ecx]` padding are cl's forms too.
- **745920 Resolutions** (asm10's 2-instruction form, not applied): the home store isn't the dead block's read. A dead
  block between the mask and the test that doesn't read it, or a dead second def there, gives the same `mov [esp+8],
  ecx` (int test) or the same coloured eax (byte test). The colour log shows why: the int-tested local is no node,
  only a frame var with the store as its one ref, its read forwarded to the `and` after the fold while dead-store
  elimination had already run; a byte read isn't forwarded and keeps it a coloured node. A ternary on a late-folded
  flag is coloured too, and every same-statement second use (a dead assignment inside the test, `bDebug * mask`,
  `m & m`, unsigned `% 2`, an if/else into a flag) folds before the narrowing. Twenty-odd forms, in the draft's note.

**Next:** 745920 needs the mask's second use gone before dead-store elimination but after the narrowing, inside one
block; nothing found does that. The five patched drafts are worked as any draft: 72cae0's sunk-merge order and
5f1fa0's operand ranks are the smallest.
