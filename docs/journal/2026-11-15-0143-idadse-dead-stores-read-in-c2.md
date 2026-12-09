# idadse: when cl 13 keeps a dead store, read in C2.DLL

From main at 15f5f517e (merged up to ba8690f71). IDA copy: `~/.cache/gtasa-pc/ida/dse/C2.DLL.i64`, notes in its
`NOTES.md`. Symptom: 2026-11-15-0143-cl13-keeps-a-dead-store-only-for-an-escaped-local-or-a-reader-folded-late.

**Read in C2**
- The per-function pipeline (renamed `compile_function_pipeline`, 107bb222): `opt_driver` (107686ba: inliner first, then
  `opt_fold_constant_branches` 1073c88a, `opt_flowgraph_build` 1070cd80, `globopt_main` 1073c99f, the loop passes),
  `lower_and_ifconvert` (107355ee), constants, `colour_driver` (1071c796), `jumpopt_driver`, the scheduler.
- `globopt_prescan_address_taken` (1073c3f5), the first thing `globopt_main` does after its set-up, walks every real
  tuple and sets the symbol's address-taken bit (+5, bit 2; for a split aggregate on every member) for each address
  operand. Folded constant conditions leave their dead blocks in the list, so the prescan still sees `&x` there. Over
  10000 real tuples it also turns part of the global optimiser off (not measured).
- `globopt_record_param_usage` (10736c34) is the per-parameter "only stored through" record of #2173.

**Checked with the logging compiler** (tiny cases in build/dse/t*.cpp, patcher build/dse/patch.py)
- Patching the two `or [sym+5], bl` in the prescan to nops removes every store kept by `if (0) f(&p)` (t4: four
  functions lose their stores), so the escape mark is what keeps them.
- Escaped store kept when a call (t4 e), a pointer loaded from memory (t15 b, d) or a loop's list walk (t3) follows;
  deleted before the return (t11, t14, also with an EH frame), before a direct global read (t15 a), a write through a
  pointer (t15 c) or a read through a parameter (t15 g).
- `uint16 m = e->mi; if (0) fs(&m); h();` gives `xor ecx, ecx; mov cx, [eax+34]; mov [m], ecx` with m in e's dead
  argument slot (t10 a), the U7 instructions; `int` gives movzx (t10 b). Through an inlined callee's `if (b)` with b
  constant: nothing (t10 d, t22).
- Escaped stores in a loop: the load is hoisted, the store isn't (t12 v1, t16 v4); two escaped vectors in nested
  loops take two slots (t7, t12).
- `bool bDebug = false; if (bDebug) ...` in the inner loop (t23-t27): the stores of the base pointers live into the
  dead block survive in the `list` slot, no reload after the inner loop, even with a call in the dead block. The copied
  vectors and the model index are forwarded or folded into the dead block first, so they are never what's stored.
- Readers removed after colouring (`||` tests, identical arms) leave a register load, hoisted if invariant (t17 g,
  t13 x4), never a store.

**Applied**
- 563950, 68dc60, 455000: their dead stores share another variable's slot, sit in a preheader or right before the
  return, which escape can't give, so `volatile` or a late-folded reader is what the original had. Late-folded readers
  tried on 563950 (by value, by address, compare-and-count, two readers: 0x34 bytes, the base pointers stored) and on
  68dc60 (the model index read in the not-mad-driver arm under a false flag, as a local or directly: nothing stored).
  No natural form found; notes at the top of each draft's comment.
- 604500 (claimed by idaframe at the time) not touched; its `&m_vecMoveSpeed` in cornerAngle's slot is the same class.

**Next**
- Find which reader forms cl can't forward to their base pointer when it folds a false flag late (a store in the
  dead block ahead of the read did not stop it). That reader would give 563950's positions.
