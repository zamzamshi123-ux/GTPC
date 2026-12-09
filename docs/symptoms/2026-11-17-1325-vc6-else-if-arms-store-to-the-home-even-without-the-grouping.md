# VC6: an else-if chain's later arms store to the home even without the block grouping

Family: locals

**Symptom:** as in 2026-11-17-0732: a variable set in every arm of an `if / else if / else` chain keeps a register
in the first arm only. The other arms store straight to its home, and after the drop the colour log prints
`uses ... refs=0` for those arms. Seen on `TriStripStripTris` (759790), bestOffset's five arms.

**Correction to 2026-11-17-0732:** the block grouping isn't the cause, so dropping the variable in a smaller round
won't fix it. This was checked by patching the logging C2 in a scratch copy, never the one `build.py` uses:
- the block counter: with the gate's 100 raised to 127 (`cmp [107ad5b8], 64h` at 10743c35), the grouping still
  runs and the bytes don't change, so the function has 127 blocks or more there;
- the variable dropped on its own: with a cave sending only the 16-range round down the one-by-one path (10743bf5),
  no kill tuple lands at any arm (t27b), but the piece over the arms still counts arm 1's def (refs=2) and gives arms
  2 to 5 refs=0 (weight -20 against -12 when grouped). The function changes elsewhere: 34 masked against the SDK
  object, against 38;
- in the first pass, before any drop, every one of the variable's nine references counts 2, so these four defs lose
  their cost in the split itself (vc6split_Rewrite, 10744e94, per #2955), not at group boundaries;
- no grouping at all: 144 masked.

**Try:** before any lever that changes how many ranges drop with the variable, check its refs on the arms of the
piece after the split, with the grouping off for that round (the cave above). If the later arms still show refs=0,
the lever has to make the split itself count those defs. The block order VC6 colours in (`blocks ... order regs`)
puts a goto-reached join after the arms again, so moving the join ahead of the tests in the source doesn't help.
