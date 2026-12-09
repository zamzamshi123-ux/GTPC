# cl 13's region kills: a block that has to start a new region can't grow past a successor an earlier region holds

Family: locals

**Symptom:** the original keeps a dropped constant (here the zero) in a callee-saved register from a test straight
after a call down through the next few blocks (`xor ebp, ebp; cmp eax, ebp` after the call), while ours makes that
test's read an immediate (`test eax, eax`) and only loads the constant a few blocks later. The split log
(splithook) shows kill tuples on the constant at the end of every block in between, and none of them comes from
colour_insert_kill_tuple (1074f0c6), so killhook.py logs nothing for them.

**Why:** after a pick drops ranges, cl 13's colour_insert_region_kills (1074ea54) takes its per-range path whenever the
function has fewer than 100 blocks (dword_1086F3C4 counts them), however many ranges were dropped. For each dropped
range, sub_1074F745 builds regions and sub_1074F4A1 walks each block's tuples. All three were read with hooks, not from
a full decompile:

- The candidates are all seven registers (0x1de). A region carries the set of registers that no tuple has used since
  the region began. A register operand or a coloured range's register removes its register, and a call removes its
  clobbers. An existing kill tuple on the range empties the set.
- A reference to the range met with an empty set gets a kill right before it (return site 1074fba0). The set restarts
  as the candidates minus the registers this block uses (the block's +40h set: the callee-saved registers busy there,
  plus those used so far). In a block reached by flooding, that also ends the region at that block.
- A block that ends with an empty set gets a kill at its end (1074fafc).
- Regions start in block-number order and flood forward into successors where the range is live. A block that STARTS a
  region gets a kill at its end and does not flood if ANY of its successors already belongs to an earlier region
  (1074fc36). When flooding, only a successor in a different region causes that kill.

Each `continue` in a loop gives the loop's latch block a second predecessor. In 4c8e60 (PreprocessHierarchy) the first
region runs from the entry straight into loop 2: past loop 1's preheader, where `xor ebp, ebp` costs it ebp, then
loop 2's head, where tv884 takes esi, then the flags test. The flags test's `continue` brings the latch into that
region. At the assoc test after FindFrameFromIdCB, the call has used up the last registers, so the read gets a kill and
that region ends. The assoc test's block then starts a new region, with ebp free, but its other `continue` edge goes to
the latch, which the first region already holds, so it gets a kill at its end and doesn't flood. Each of the next
blocks (the doors test, the inc, the 0x2 test) then starts a region of its own with nothing in it, and gets an end
kill too.

**Try:** to find out which kills cut a range, log sub_107271B3 (al = range, edi = the link to insert after) and
sub_1074F4A1 with its entry set and the block's +40h set (helpers/c8f/: newkhook.py, f745hook.py, f4a1hook.py, all on
top of splithook). Then check, for the block where the piece should start, whether one of its successors is reached
earlier by another path, such as a second `continue`. A probe that gives the `continue` edge a block of its own (`if
(assoc.pObject == NULL) { gProbe = 1; continue; }`, a volatile store) lets the block flood, at the cost of the probe's
store. A `goto next;` to a label at the end of the body does the same with no code: the label's block stays separate
until after colouring. That alone left 4c8e60 only 3 bytes off (tv884's frame slot). Those went once the first skip
was written with its own copy of the increment (`{ i++; continue; }`, with `next: i++;` at the end and no increment
in the `for` header). The copy is cross-jumped after the frame is laid out, so it gives tv884 one more frame
reference (FAKEMATCH #3036).
