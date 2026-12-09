# solo33: what numbers C2's temporaries, and natural levers for the operand-order drafts

Taken: the operand-order drafts `CCam::Process_AttachedCam` (512b10), `CCam::Process_M16_1stPerson` (5105c0),
`CCarAI::UpdateCarAI` (41da30) and `CCover::Update` (6997e0), and the cleanups #2340 and #2345.

## What was done

- Small cl 13 units, one construct at a time before, between and after a straight-line common subexpression and two
  loops, read through the `commute` lines' `tv` numbers. The rules are in
  docs/symptoms/2026-11-14-0716-what-numbers-c2s-temporaries-an-il-node-each-in-two-passes.md: two passes (straight-line
  temporaries in source order, loop pointers after the whole function), about one per IL node, float getters one each,
  reference getters none, `?:` getters a temporary of their own.
- Helpers (scratch, not committed): `tvwhy.py UNIT FUNC LINE|SNIPPET [--nm] [--op add]` compiles the unit with the
  logging cl, takes the line's last commute per operation, says for each pair what its rank comes from and which
  shifts turn it round, and for modelled operands (variables, tv, reads through them, conversions and products of
  those) the whole operation's order for every tv or every `$` number shifted by -8..8; `rs.py` sweeps source variants
  of a real unit and prints the target lines' commute operands; `inlseq.py` lines the DWARF's inlined calls up with the
  draft's calls.
- #2340 (Service, 4f0000): Android's and the DWARF's `m_ListenerVolume` at the three SetChannelVolume calls gives the
  original's order with the brackets gone, but the direct read copies the argument with `mov` where the original has
  `fld`/`fstp` (the getter's bracketed return), so it isn't the original's form. Noted by the function; tag kept.
- 512b10: 1 to 7 ints at the top fix the first sum only at 1 (a freed number reverses the pair), the second at none;
  the DWARF's debug CVectors are 6 symbols and leave both off. Noted by the draft.
- 6997e0: the DWARF has no GetMoveSpeed or GetUp inline, but both return references and the direct members leave the
  three squares' tv numbers as they are. Noted by the draft.
- 41da30, 5105c0 and #2345, read against the DWARF only, nothing compiled: 41da30's inlined calls have the draft's
  four GetPosition() per distance; 5105c0's extra no-location floats (the M16_1STPERSON rates, alphaLimHeliCam) are
  statics clang folded, which the draft has; #2345's stretch already calls the float getters the DWARF lists. No change.

## What was learned

- Only nodes ahead of a straight-line temporary move it; anything anywhere moves a loop's pointers. Unused locals move
  `tv` numbers only by pools of 32, which is why they never fix a `[tvN+0]` pair.
- A one-instruction getter missing from the DWARF's inline list doesn't mean the original read the member: the bytes
  can need the getter (a bracketed float return reaching a call argument through the x87).

## Next

The four drafts and two tags still need 1 to 8 nodes the source doesn't have; `tvwhy.py` says how many for each. A
float getter for a member read, where the original's DWARF lists the inline and the value only feeds arithmetic, is
the first natural lever to look for.
