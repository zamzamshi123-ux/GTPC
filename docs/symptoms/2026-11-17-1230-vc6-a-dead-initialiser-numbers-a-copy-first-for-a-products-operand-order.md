# VC6: a dead initialiser numbers a variable first, which orders a product's operands without moving registers

Family: order

**Symptom:** a product of two variables multiplies them in the wrong order (`imul ecx, eax; imul ecx, edx` against
the exe's `imul ecx, edx; imul ecx, eax`), and the registers are right. Changing which variable is computed first
gives the right order but swaps the two registers.

**Why:** VC6's `commute` log sorts a commutative product's operands by a key of (class, symbol number × 32), highest
first. The symbol number is the variable's first reference in the IL, not its declaration. The register tie between
two such variables follows their priorities, which also change when the code order changes.

**Try:** give one operand its own symbol through a copy, and reference the copy first with a dead store: `RwUInt32 w
= 0;` at the top of the block, then `w = levelWidth;` where it's needed. The dead store produces no code, but it
gives w the lowest symbol number, so `levelHeight * w` sorts as the exe has it. An `if (0) { w = 0; }` does the same.
In 81f360's skip path this put both products in the exe's order. Without the dead store the second product swaps (3
off); without the copy the registers swap (15 off). Declaration order and scope change nothing (#3023).
