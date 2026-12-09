# 2026-11-15: VC6's stack frame read from C2.DLL; RxLockedPipeUnlock matches (vc6frame)

**Question:** how VC6's C2 (9044) gives stack slots to locals, `$T`s and spills, for the five RW drafts #2619 left as
"frame layout" (754e20, 7578c0, 7c9680, 805f40, 8149e0).

**Answer, from the binary (a copy of C2.DLL in IDA):** the same four steps as cl 13's (docs/decompiling.md#the-stack-frame,
#2554). The driver (1070dafa) lists the variables (1070ddc4: blocks in their order, each real instruction's sources then
destinations, every operand naming a C2 temp, local/`$T` or argument still in memory counts 1, and a call's alias operand
counts 1 for each of its members), keeping the list by size ascending, then references descending, a variable moving
up only past same-size ones with strictly fewer (10713312); then works out liveness and conflicts per block with the
alias members of address and call operands (10747ab3, 10747f67); then packs (1074764f: arguments keep their slots, a
variable takes an argument's slot at least its size it doesn't conflict with, else the newest earlier slot at least
half its size, else a new one, 1074855e; if any took an argument's slot and the new slots reach 112 bytes, they're
packed again without argument slots) and, past 128 bytes, sorts the slots by references x 1000 / size (1076fc94, the
same quicksort). Alignment is the variable's own, capped at the function's (4 by default). Only the structure offsets
differ (a variable's size at +20h, its references at +34h, next/previous at +2Ch/+30h).

**Checks (logging VC6, listings):** two `volatile int`s, the more-referenced lower; a 4-byte local below a 40-byte array
in a small frame; a 100-byte array with 12 references below a 60-byte one with 2 when the frame is 160 bytes (sorted),
and the reverse at 120 bytes (not sorted); a local in a dead argument's slot. All as predicted.

**RwError temporaries:** RWERROR's block-local RwError is address-taken, so it's live with its block only and the
caller's blocks share one slot. An inlined helper's RwErrors conflict with each other when the call's value is used in
an expression; they keep their own scopes when the value goes straight into a local (seven tiny cases;
docs/symptoms/2026-11-15-1124-*).

**Applied:**
- 805f40 RxLockedPipeUnlock: MATCHED (0 against rwcore.lib's object, then try-func). `pipeline =
  PipelineUnlockTopSort(pipeline);` gives the 0x14 frame (libGTASA's DWARF has no result local, so the parameter is the
  local), topSortBlockSize computed before depChaseBlockSize, and `numOutputs == 0` tested first (the object stores the
  tested register as the NULL). PipelineUnlockTopSort is now plain `static`.
- 754e20, 7578c0, 7c9680, 8149e0 inline nothing, so the RwError rule doesn't reach them; their slots are the list order
  above (references and when each reached its count). Without a VC6 frame log stage, which variable's count differs
  wasn't pinned down. A VC6 hook like cl 13's `frame` lines (the list insert at 10713312, the packing at 1074855e) is
  the next step.
