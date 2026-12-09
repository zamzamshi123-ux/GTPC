# A case left by a goto to another case's end is threaded with that case's arms and goes ahead of their jumps

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a switch case's short tail (`mov al, 3; jmp`) that the original keeps right after the table jump is
merged here into an identical arm of another case (`merge tail ... kept jmp@` that arm's line in the blocks log),
because the other case's if/else arms were threaded onto the switch's end label later than the case's own `break`,
so their jumps are ahead of it in the label's list (2026-11-14-2316: the first live jump P keeps its copy).

**Try:** leave the case by a `goto` to a label put just ahead of the other case's `break;` (where its if/else arms
join), and write the case first in the switch. The goto's jump goes through the same join as those arms and comes
out ahead of them: in `CTaskSimpleGangDriveBy::LookForTarget` (627600) FIXED_RHS's `goto` made its jump P against
the AI_SIDE `nChooseLR == 1` arm's (`merge tail ... at@6828 ... swapped=1`), but FIXED_LHS's `break` still came
after it, so FIXED_RHS's copy followed FIXED_LHS's `jmp` and was swapped away (rule 2). With FIXED_RHS also written
ahead of FIXED_LHS, FIXED_LHS's copy is merged first, FIXED_RHS's starts right after the table jump and is kept, and
the function matches. A goto in both fixed cases kept FIXED_LHS's copy instead (3 bytes). Both the goto and the case
order are invented text: FAKEMATCH (#2686).
