# Which tail copy cross-jumping keeps: the exact rule, with byte costs

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** a draft's block layout differs only in which of several identical tails (`mov al, 3; jmp`, `xor eax, eax;
jmp`) is kept and which jumps into it, or two copies the original keeps apart are merged here (or the reverse). The
blocks log's `merge tail ... kept jmp@ swapped=` lines name the pair but not why that pair, and the 2026-11-13-1204
symptom's "1 or 2 an instruction" cost and "a table jump counts" don't predict all of them.

**Try:** the rule as read in cl 13's `C2.DLL` and checked against an instrumented copy of the logging compiler
(`/home/owner/.cache/gtasa-pc/ida/jmp/`: NOTES.md and a hook that logs every pair, its matched length, stop and
cost). The jump optimiser (`10755fcc`) walks the instructions once per pass, in order, up to 17 passes; at each
label it runs the tail merges for every unconditional `jmp` to that label (`107522a1`), at each `jmp` it tries
`merge sunk` (`1075353a`). So merges happen in instruction order, a label's pairs all at once. The label's jumps are
taken in the order of its jump list, whose front is the jump attached LAST: front-end `break`/`return` jumps are
attached in source order, so they sit in reverse source order, and jumps moved there later (threaded from an inner
`if`'s end label, or retargeted by an earlier merge) sit in front of them. The first live jump P is paired with each
later Q (`10779cff`), walking back from both while the instructions are identical (labels are skipped):

1. Q's copy starts right after an unconditional `jmp` or a return, or Q is the arm of an `if` whose `jcc` jumps to just
   past Q's `jmp` and whose `jmp` runs straight to the function's exit (`1077a0e7`): Q's copy goes, P's is kept.
2. Otherwise, if P's copy starts that way: swapped, P's copy goes and Q's is kept (`swapped=1`).
3. Otherwise they merge only if Q's copy's encoded size in bytes, counting its 5-byte `jmp` and summed from the copy's
   first instruction until the sum reaches 20, plus what already merged at either jump, is more than 20. A sum that
   lands on exactly 20 doesn't merge (two 10-byte `mov [g], imm32` stores never do, however many follow). One
   exception: a Q copy that starts right after a switch's table jump merges at any cost, but the table jump doesn't
   count for step 2, so as P it keeps its copy against fallen-into ones.

Checked: `mov eax, [esp+c]` and two 5-byte global stores plus the `jmp` (19 bytes) don't merge, three (24) do, one
10-byte and one 5-byte store (15) don't, two 10-byte stores (20) don't; 627600's four FIXED cases merge in exactly the
rounds and into the copies the rule predicts (the first identical P in list order); 747eb0's `WM_TIMER` copy (after a
`jmp`) as P against `WM_LBUTTONUP`'s (after a call) is swapped; a `d = 3; break;` case laid out first after the table
jump keeps its copy against an earlier `if (x) { d = 3; goto end; }` (P against a fallen-into Q, 7 bytes), and the same
case laid out second (after the first case's `jmp`) is swapped away into it. So the copy kept is the one whose jump is attached
LATEST among those that are fallen into; a copy after a jump survives only as P against other copies after jumps, or
after a table jump against fallen-into ones. To move which copy is kept, change which jump is attached last (where the
`return`/`break` is written, whether it's threaded out of an inner `if`), not the copies themselves.
