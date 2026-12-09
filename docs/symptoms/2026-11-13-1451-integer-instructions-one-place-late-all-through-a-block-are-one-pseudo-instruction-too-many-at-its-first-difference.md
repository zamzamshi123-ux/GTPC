# Integer instructions one place late all through a block are one pseudo-instruction too many at its first difference

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** in a block of float arguments and calls, every difference is an integer instruction (`push ecx`, `cdq`,
`push offset`, `sub esp, 8`, a `mov` to a slot) one place after the x87 instruction the original has it ahead of, from
one point to the block's end. `CHud::DrawSubtitles` (58c250), 43 bytes in three blocks, each argument written with
SCREEN_SCALE_X/SCREEN_SCALE_Y (`((a) * ((float)RsGlobal.screenWidth / 640.0f))`).

**Try:** read the `sched cycle` lines of the block at the first difference only. The scheduler issues two nodes a
cycle, and a bracket's `#615` pseudo-instruction takes one of the two places: here `cycle=24 ... -> 16 17` issued the
y argument's outer bracket with its `fstp [esp]`, so the `push ecx` for x waited for cycle 25, where the `fild` of x
goes first. Without node 16 the `fstp` would take the `push` as its pair (worked out from the log's rules, the matching
form's log wasn't read). So the argument has one bracket pair fewer in the original, and the later differences of the
block follow from it (don't model them: the widescreen PrintString's `cdq`, `push` and `sub esp, 8` all came right with
SetScale's two arguments changed; with the other blocks right, x alone left 3 bytes and y alone 17).
Then look at what Android's source writes at that site: it has `CTheScripts::MessageWidth * (RsGlobal.screenWidth /
640.0f)`, the macro's body without the outer brackets, and that form fixed the second block (23 -> 10 bytes). The
widescreen SetScale has no Android text (its source differs there) and took the same form, as FAKEMATCH #2268.
`RsGlobal.screenWidth / 640.0f * 0.58f`, with no bracket at all, was 453 bytes off: the inner pair is the original's.

The third block was a sum's order, not a node: `a * 0.5f + b + SCREEN_SCALE_X(40.0f)` added the 40 to `a * 0.5f` first and
shared the last `fadd` with the other branch's `a * 0.5f + b`, where the original adds `b` first in both. Brackets
round `a * 0.5f + b` (the other branch's whole expression) gave it; brackets round the whole argument, which an earlier
pass had kept for being closer in bytes, hid that.
