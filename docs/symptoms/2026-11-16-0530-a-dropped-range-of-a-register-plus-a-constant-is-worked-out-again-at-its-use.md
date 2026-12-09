# A dropped range of a register plus a constant is worked out again at its use

Family: locals

**Symptom:** the original works a local of the form `this + k` out at its one use (`lea eax, [esi + 7]` right before the
`push`), where ours works it out at its declaration and keeps it in a callee-saved register (`lea ebp, [esi + 7]`). It
looks as though the original's local had no live range at all, as a dropped range normally ends up in a stack slot.

**Try:** read it as a range cl 13 DROPPED, not one it never made. When the colourer drops a range whose value is a
register plus a constant, the split doesn't store it: its piece holds both the def and the use, so the `lea` moves down
to the use and takes a scratch register. In 6e1a60's inlined DoHeadLightEffect(1, ...), lightFxId2 shows it in the log
(`dropped id=112 _lightFxId2 prio=-11`, then `node id=132 _lightFxId2 prio=68 weight=4 ... -> eax`) and comes out as
`lea eax, [esi + 3]` at the second RegisterCorona. So look for what takes the local's last free registers in the
original before its turn (in 6e1a60, dotProd's integer range and the type's `$T`), not for a source form without the
local.
