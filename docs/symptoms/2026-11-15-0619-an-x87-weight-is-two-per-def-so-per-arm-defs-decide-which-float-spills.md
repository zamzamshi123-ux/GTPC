# An x87 weight is two per def, so per-arm defs decide which float spills

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** the original spills one float of a pair where ours keeps it and spills the other (or keeps both), and
the `x87 node ... weight=` lines show the two ranges tried in the other order. C2's weights (107a43c3, optimised build)
for a 4-byte float are: +2 per def (times 2^loop depth), 0 per read (only a last-read `fld` of some symbol kinds
counts), -1 per 616 copy-in, -2 per 617 copy-out, and -1 for every edge into a block where the range is dead (a
branch that redefines it). Ranges are tried by weight, ties by the higher order (the later-defined), and #2481's rules
then refuse the later one.

**Try:** count defs. cTransmission::CalculateDriveAcceleration (6d05e0) matched when fScale's final web got a def in
each flag arm (Android's `fScale = 1.0f + k * fMult * fMult;` per arm: 5 defs, weight 10) instead of one `fScale +=
1.0f` after the chain (3 defs, 6): fScale is then tried before fMult (4 defs, less the nitros arm's edge, 7), and
fMult's `= 1.0f` written ahead of fScale's constant in the first two arms is refused by the "above" rule, stored with
`mov imm` where it stands and reloaded at the arm's end, exactly the original's. The hooked logging C2
(`ida/x87/kit/hk.py`, its NAME is now 0x1084bbf8 after patch-c2.py's later caves) prints the `above`/`chk` lines.
