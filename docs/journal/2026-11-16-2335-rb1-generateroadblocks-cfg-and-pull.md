# 2026-11-16: rb1, GenerateRoadBlocks' CFG, its 14 bytes and the pull it lacks (notes)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54): built the original's CFG (compact exe) and the draft's
from their absolute branch targets and paired the blocks. Accounted for the size difference. Read the late layout
pass's pull in C2. Built a replica of the function's branch structure, changed one feature at a time, and ran two
source experiments on the real text. No source change; the draft's comment has the note.

**Learned:**
- The CFGs are identical: 49 blocks each, paired one to one from the entry, every edge and jcc condition the same.
  The bodies differ only in relocations. The one unpaired block is the paired loop's alignment pad. So the
  difference is block order alone.
- The 14 bytes (0x952 against 0x960) are 7 of the original's padding (its code is 0x959) plus 11 for three branches
  the original encodes near and ours short (the script's distance `jp`, the `je` on bSafeToCreate and the create
  block's `jmp`, close to their targets in ours), less 4 for the paired loop's pad (7 bytes in ours, 3 in the original).
  Nothing is left unexplained.
- The pull (10761e35, end finder 1076259c, move 10762672) moves the range between the jump J and its own label L to
  just after E, the first unconditional `jmp` from L, then deletes J. There is no jump forwarding: L is J's own
  operand. The pull needs J's next item to be a label other than L, L further down, and the last real instruction
  before L unconditional (1070bfca). E must be a plain `jmp`; the walk passes jccs and labels, so a chain of several
  blocks moves in one pull. The chain therefore lands exactly where J stood. The Width arm's own jump survives to be
  copied in the second loop, so J has to be a separate jump right after it, with only labels between. That follows
  from the code, not just from a few outputs.
- The reverse postorder is taken at the start of the optimiser (10735cd3, called from 1076880f in 107686ba). There the
  outer test's `je` to the else arm is the first edge the walk follows, so the else arm and the script block finish
  first and are laid out last. A block reached only from the outer test always lands right before the else arm,
  which leaves a jump to the next instruction. Anything between the Width arm and the paired search has to be
  reached from the Width arm, or made after the ordering.
- The replica (scratch, the same branch shapes, calls as markers) lays out as ours. These left it unchanged: no
  else store; one outer test; the Width test inverted (the Width arm then goes after the paired search); the Width
  arm leaving through a label of its own. Dead code after the Width arm is gone before the layout. Only a jump from
  the end of the Width arm to the else arm (`if (Gen) continue; goto ELSE;`, invented, another CFG) gave the
  original's order. The log shows `invert`, then the pull of the else store and the script block behind it.
- On the real text, a guarded bottom-tested loop (`if (ListNode < MIN(...)) do { ... } while (++ListNode <
  MIN(...));`) keeps a second loop test, so it's another CFG. The five distance tests as one condition with one
  `InOrOut[ListNode] = false` arm give the same pre-layout order and the same 0x952 bytes.
- libGTASA's line rows show no inlined subroutine at the script block (304-318 are the function's own lines), so
  the inline-with-early-return idea has nothing behind it.
- A pre-layout dump needs only C2's `push esi; call 10761e35` at 10756f30 replaced by six `nop`s (the pass ends in
  `ret 4`). Do it in a copy of build/logging-cl/BIN.

**Decided:** notes only; nothing invented kept.

**Next:** look for a construct that gives the Width arm a successor at ordering time which later folds or threads
away, or a cross-jump that leaves a jump-only remnant right after the Width arm. Check each in the NOLAYOUT dump.
