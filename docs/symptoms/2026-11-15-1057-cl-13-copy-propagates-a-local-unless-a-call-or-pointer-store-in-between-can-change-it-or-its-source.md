# cl 13 copy-propagates a local unless a call or pointer store in between can change it or its source

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original copies a value into a local of its own (for a float, `mov eax, [src]; mov [esp+N], eax`) and
later reads that slot, where the draft has no slot and reads the source itself (a parameter's member, `[esp+0ECh]`).
Or the original's compares read the local, where the draft's read the value it was copied from. Neither `const`, a
member read in place of an inline getter, a struct or array local, a reference nor a pointer changes it. Seen in 6e91d0
(the four Start*Waves locals, #2615) and 4e2ee0 (the bike clamp's `fRatio = fForwardSpeed`, #2593).

**Try:** work out the rule below for the copy. C2.DLL (13.00.9466) does this in the global optimiser, so only under /Og
(with `/Og-` every copy is kept). Take a use of `t` that only `t = x` reaches. It reads `x` in place of `t`, and `t` gets
no slot, unless something on a path from the copy to the use may write `t` or `x`. These count:
- a direct store to `t` or `x` that is still live. A dead store to the source is deleted first and doesn't count.
- any call, or any store through a pointer, but only for a variable in the call's kill set. That set holds globals,
  statics and memory reached through a pointer (`p[2]`). It holds a local or parameter only if it ESCAPES: its address
  is passed to a call or stored to memory. The local escapes even when that code is in a block a constant condition
  kills (`if (0)`), because the escape mark is set before such blocks are removed. Taking the address alone doesn't
  count: `const float *q = &t;` with `q` unused, or `&t` passed to an inline function by reference.

The rule doesn't depend on the type or size (int, float, a whole struct and an array element behave alike), on how many
uses there are, on a loop, on the use being in another block, or on exception handling being in the function.
Patching `globopt_prune_kill_sets_to_escaped` (C2 1073957e, which drops every symbol without the escape mark from the
kill sets) to `ret` keeps every copy. Nopping the escape mark (`or byte [eax+5], 4` at 10735fb1, in
globopt_mark_escaped_address 10735f68) propagates an escaped local again. With no call or pointer store between copy
and use, escaping changes nothing (4e2ee0 with `&fRatio` or `&fForwardSpeed` passed in an `if (0)` still compares
against fForwardSpeed). So a copy the original keeps needs one of: a live redefinition of `t` or `x` on the way, a
second definition of `t` reaching the use, a global or escaped source with a call between, an escaped `t` with a call
between, or `volatile`. For 6e91d0, passing the four locals' addresses inside an `if (0)` gives the original's frame
and copies and leaves 61 bytes, all in one scheduling window (`volatile` leaves 97). Android's text has no such code, so
the draft wasn't changed. In libGTASA, from the switch's second Floor (line 3515) to CamPos (3573) there are 58
lines, where Android's text has 11 (1883 to 1894), and none of them has a row. That fits code removed there, but
doesn't prove it. Tiny cases and C2 addresses are in the IDA kit
(`ida/copyprop/NOTES.md`).
