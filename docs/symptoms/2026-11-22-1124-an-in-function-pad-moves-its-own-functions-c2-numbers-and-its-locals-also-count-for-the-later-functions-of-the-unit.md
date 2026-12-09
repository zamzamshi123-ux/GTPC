# An in-function pad moves its own function's C2 numbers, and its locals also count for the later functions of the unit

Family: tools

**Symptom:** a FAKEMATCH pad inside a function body (unused valued locals, a no-code probe) is due for a backed
replacement, and the usual count levers (DWARF types, declarations, moved definitions) are what you'd reach for. Or the
pad's own function has been fixed some other way, and taking the pad out breaks functions further down the file.

**Try:** treat the pad as two things. pad (2026-11-22, no PR) re-tested all 15 pad and count-lever tags on main
a04273e92 and ff1c60be4, removing each and sweeping its count, whole-file try-func per variant
(`~/.cache/gtasa-pc/fm/pad/bin`):

- **What it fixes is its own function's C2 numbers** (the register and operand ranks that follow symbol numbers,
  [11-13-0342](2026-11-13-0342-operand-order-is-logged-ranks-from-c2s-symbol-numbers.md)), not a file-scope key. So
  nothing outside the body reaches it, and every one was still needed and already minimal: each count below the tagged
  one differs (#2104's 427740: 0-10 differ, 11 only; #3014's 42de80: 0-4, 5; #2101's 6f7900: 0-19, 20; #2671's
  6feda0: 0-38, 39). Their DWARF locals and inlined calls agreed with the text, so no dropped original local was
  there to stand in for them.
- **Its locals are also count symbols for what follows** (a named local costs 1,
  [11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md)). Removing
  #2104's pad (carctrl.cpp:4435, 11 locals and an increment) breaks 42d0e0, 42de80 and 430050 as well as 427740, as
  they're count-fragile and come after it in carctrl.cpp. So even a backed fix for a pad's function has to pay its
  count back to the functions below it, or keep them inside their windows (cwprobe on the result).
