# A guarded do-while gets a `for` loop's numbers but not its down-counter

Family: loops

**Symptom:** a numbering tag needs one more early temporary at a pool race and none at the late peak, and a `for`
loop rewritten as `i = 0; if (n > 0) { do { ... } while (i < n); }` gives exactly the right numbers, but the loop's
code changes. CMenuManager::PrintMap's legend loop (575130, #2970).

**Try:** know what each form gives before trying it. lds (#4139, 2026-11-25, hooked logging compiles) found:

- The guarded do-while's explicit guard is a compare temporary made at the import, which the late pass doesn't keep. A
  `for` gets its entry test later. So the guarded form has the same late peak and +2 early temporaries at the import:
  in PrintMap the early class opens pool 1024 first, the peak stays 1024, the late pass starts at 1440 and the CRect's
  `$T`s are 1061 to 1067, every number the original's. Three guard spellings, `++i` in the test and a count local give
  the same, and so does a plain do-while or one with a bracket on top (peak 1023).
- But cl strength-reduces the `for` into a down-counter (`lea eax, [esi+3]` ... `dec esi; jne`) and not the guarded
  do-while (`inc ebx; cmp ebx, esi; jl`), and AreaName moves into `ebp`: 1159 bytes from +a36, 0x11e2.

So a guarded do-while is a numbering lever only where the loop has no down-counter to lose. Compare the late-temporary
table's `for` against `if (n > 0) do {} while` row
([11-25-1407](2026-11-25-1407-a-late-temporarys-number-is-32-times-the-pools-opened-before-the-late-pass-plus-the-late-temporaries-before-it-so-a-dead-block-in-a-big-function-moves-only-pools.md)),
which measured the late side (`for` +8).

**Issues:** #2970 (closest readable candidate; still blocked).
