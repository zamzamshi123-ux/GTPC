# VC6 walks an `||` test's then-block after the code that follows it

Family: flow

**Symptom:** a RenderWare draft's scratch registers (eax, ecx, edx handed out round-robin) are one turn off from the SDK
object's after an `if (a || b) { RWERROR(...); goto fail; }`. vc6rot's rothook shows VC6's register pass reaching the
then-block only after the statements that follow the `if`, so its pick comes after theirs. The same happens with `&&`,
`!(... && ...)`, nested ifs, an else arm, an empty then-arm and a `?:` in the condition. A test with one comparison
(`if (a) { ... }`) is walked in place. When several such blocks are identical, the jump optimiser later merges them
into one, but each copy has already taken its turn, so where the SDK object's turns sit tells you where the blocks were
walked.

**Try:** if the SDK object needs the block walked first, make the `||` a value: set a local flag to it and test the
flag (`badVersion = (a) || (b); if (badVersion)`), and tag it. An inlined static helper returning the `||`, or
`if ((a || b) != FALSE)`, give the same bytes; an else-if after the test before it doesn't (fm-2864). A `goto` into the second of two single-comparison ifs gives the same bytes.
Two plain ifs, one per comparison, walk two blocks and take two turns. In PlaneSectorStreamRead (763310, FAKEMATCH
#2864) each of the four subtree arms needed its bad-version RWERROR walked between the version test and the read
(`lea eax, &version`, then the error block's `lea ecx`, then the flags push in edx). That took it from 71 lines to 53,
and the subtree tests written in the arms to 29. The rest was asm22's empty then-arm in the left world arm's test,
which keeps that arm's store and test out of the left plane arm's tail (`jne right; jmp fail`). With both, it matches.
