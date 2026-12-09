# A local's location list names the variable in a block the line table gives as line 0

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** the question is which local the original used in one case of a big switch (a tag says Android's names give
cl the wrong operand order), or where a flag the draft doesn't have was set. The original's code there is merged, so
the line table gives it line 0 and `locals.py` only lists the declarations.

**Try:** dump the variables' location lists, `llvm-dwarfdump --debug-info --name=<mangled> -c lib/armeabi-v7a/libGTASA.so`
in ../gtasa-android, and look up the block's addresses in them. Each range says which register holds which variable
there, merged code included:
- `ProcessCommands0To99`'s global-global float add (block 32b8e2, both `GetPointerToScriptVariable` calls with r1 = 0)
  has `pGlobalVar` in R5 over [32b8ee, 32b8f8), and `pLocalVar` has no range in that run of cases at all. So case 89
  uses Android's `pGlobalVar`/`pGlobalVar2`, and #1118's `pLocalVar` is there only for cl's operand order.
- `CAEPedAudioEntity::Service`'s `bOnBike` goes from `constu 0` to `constu 1` at 399ba0, the first instruction of the
  vehicle block, so the original sets it true there. (That compiles the same here.)

A `DW_AT_const_value` on a local means one value for the whole function. clang only treats a value set in the entry
block as valid throughout, so other assignments either never happened or were dropped when clang if-converted them
(`temp_float` in `ProcessCommands700To799`, #1273).
