# VC6: a range gets no register when its last free register goes to a neighbour, or its weight isn't positive

Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.

Family: locals

**Symptom:** under VC6 a RenderWare draft keeps a variable (or a piece of one) in a register where the SDK object
keeps it in its stack slot and reloads it at each read, or the other way round. Raising or lowering that variable's
`prio` does nothing, because prio only orders the colouring; whether a range is coloured at all is decided by its
WEIGHT and by its free set, which the log's `node` line shows only for the ranges that reach their turn.

**What VC6 does** (read from VC6 C2.DLL, notes in ida/vc6spill/NOTES.md; checked on five tiny cases and 80e270):
- Every range has a weight next to its prio: 2 per def or use of a variable times the block's loop factor (1, 2, 4...),
  minus 2 per reload from or store to its stack home that a split put there. A constant's use counts 1 only against a
  memory operand (a store of 0, a push), its load counts -1. A parameter's range starts with a reload at its first
  use, so a parameter read once has weight 0.
- Ranges come off the list by prio. One with weight > 0 is coloured if it still has a free register. One with
  weight <= 0 is first put back at the end of the list (a `memory` line followed by a second `node` line later), and
  at its second turn it is cut into pieces or left wholly in memory.
- When a range takes a register, every neighbour left with no free register is dropped at once, before its own turn,
  and has no `node` line. A dropped range is cut into pieces: inside a block, a read that is the value's last there
  becomes a plain memory operand with no register, a read followed by another one reloads it into a new piece, and
  pieces join across blocks only where the value is already in a register on some path in and read later on some path
  out. Then every uncoloured range gets its prio and weight again, and a piece with fewer than two references and
  weight <= 0 (a def plus its store, or one reload plus one read) goes to memory with no log line.

So a positive-weight range ends up with no register only when the ranges coloured before it take its last free
register. Something that never gets a register in the SDK object, but does in ours, needs either a neighbour ranked
above it that takes that register, or weight <= 0.

**Try:** with the hook in ida/vc6spill/kit/sphook.py, read the `drop` lines after each `pick` and the `npw` lines
(weight <= 0). Then decide which of the two causes fits:
- If the SDK object's range lost its register to a neighbour, find a range of positive weight and higher prio that
  holds its last free register. In 80e270 the zero's piece over the render-state calls has 35 references and weight
  0, so it is put back, and vertices' piece (weight 4, prio -68) takes ebx. One more zero use against memory gives
  that piece weight 1: it takes ebx first, vertices' piece is dropped, and the entry is then the SDK object's.
- If the SDK object's range has weight <= 0, it needs one more reload or store on its edges, or one read fewer.

Adding a read through a register does nothing, since it adds the same 2 to every range it touches.
