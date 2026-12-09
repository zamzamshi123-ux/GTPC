# 2026-11-12: gz1, rw28's early-zero and find-or-append forms tried on cl 13

**Done.** rw28 matched three VC6 RenderWare drafts with two forms: a NULL set at its declaration, where the original
zeroes early, and a find-or-append that stores at the search's index. gz1 checked whether cl 13 (game code) responds the
same way. The two forms were measured on matching game functions with `try-func.py --flags /DNONMATCHING`, which records
nothing, and on a scratch file compiled with cl 13. Then all 196 game drafts not in config/rewritten.csv or Audio were
compared against the original, to find where the original zeroes a register earlier than ours does.

**Learned.** cl 13 places a zero store where its statement sits. A declaration's initialiser and a separate assignment at
the same point give the same bytes (GetNearestFreeAccidentExceptThisOne, 56cf90). Moving the assignment later changes
the order, the registers, the register an argument is loaded into, or the frame (ComputePursuitCopToDisplace, 562b00;
FindObjectToSteal, 56dbd0). Under VC6 the same move changed the registers and the frame. In a find-or-append,
`list[count++] = x` and `list[count] = x; count++` give the same object. Storing at the search's index changes which
counter indexes the store. In the scratch file neither change moved a count between a register and a stack slot, as it
did under VC6. In 48 of the 62 drafts with an early `xor`, ours already has it at the same instruction as the
original. The other 14 differ for other reasons, and none of the free game drafts has a find-or-append. So no draft
matched or got closer. Details are in docs/symptoms/2026-11-12-1325.

**Decided.** No source changes. Four of the 14 (58b180, 606ba0, 69ea30, 71a220), and FireSniper (73aac0), whose
original zeroes bl where ours makes a call, are claimed by zsrv's game-pass3 agents for statement-level variant passes, which cover moving zero stores, so they were left alone.
ClearThisBigPrint (69ebe0) was claimed, tried (24 store orders, two declaration orders) and released unchanged.

**Next.** None from this sweep. If a game function with a find-or-append comes out of asm, try storing at the
search's index first.
