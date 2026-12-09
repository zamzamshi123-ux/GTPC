# cl 13 cuts a dropped constant only where a kill is on every path, and drops its byte reads with its last byte register

Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.

Family: locals

**Symptom:** a constant the original keeps in a register over one stretch and reloads further down (`mov ebx, 2` twice)
is immediates in ours, or the reverse, though both have the same reads of it; or a byte compare with a constant is
`cmp cl, bl` in the original and `cmp cl, 2` here (or the reverse).

**What cl 13 does** (C2.DLL, colour_spill_dropped_ranges 1074d99c and its helpers; ida/constsplit/NOTES.md). A dropped
range, constant or variable, is cut into pieces in three steps, once per colouring pass:

- Each block gets the range's register liveness (backward, 1074dc23) and "availability" (forward): it is available at
  a block's entry when it's live there and available at the end of SOME predecessor, and at a block's end when it's live
  there and the block references it or it was available at entry. Kill points take it out of both: a call with more
  ranges live across it than registers, any instruction where as many ranges are live as there are registers (both put
  in before colouring, colour_build_interference 107244a6), and the kill points C2 adds after each pick at the
  boundaries of the blocks where the ranges that pick dropped are live (1074ea54).
- Pieces are joined over every edge where the value is available on both sides (1074d5fb, union-find); a block keeps one
  piece from entry to exit unless it defines the range. So a kill on ONE path doesn't cut: the piece runs through the
  join, and a load goes on the killed path. Only a kill on every path between two reads cuts.
- Then each block is walked forward (1074e41d): a read with a piece in a register uses it; a read with none that is the
  range's last before the next kill or the end becomes an immediate (constant) or a memory operand (variable); any
  other read starts a new piece with a reload.

A constant has no def, so its first piece runs from its load block to its last read, and passes 1-3 often only trim it.
In CamControl (527fa0) the first pass's only kill of 0x12, 2, 6 and 3 is one pressure point on one path: each stays one
piece over 600-950 blocks, losing about 44 blocks a pass, and breaks up only in passes 4-7.

**Byte reads:** a constant read as a byte (`cmp cl, 2`, a byte store of 0) can only be in eax, ecx, edx or ebx, and
across calls only in ebx. When a pick leaves such a constant with no free register, C2 (107794c1) turns every byte read
of it into an immediate at once and drops it, before any split. In CamControl the tail's bool JustGoneOutOfObbeCam takes
ebx in pass 3 while 2's piece still reaches the tail, so the train test reads 2 as an immediate, where the original
has `cmp cl, bl`. In AddAudioEvent (4dd4a0) the 50 case's constant takes ebx in pass 1 and the zero (byte reads, prio
-52) loses it; in pass 2 the 16 case's constant does the same to the zero's one big piece, which is then cut per case
into immediates. The original keeps 0 in ebx for the whole function and 10h, 21h and 32h in ebx in their own cases.

Checked with hooks that log each piece (ida/constsplit/kit/splithook.py): s1 (calls), s2 (a pressure point, then a
pick's kills in every block), s6 (a bool takes ebx and the constant's byte read becomes `cmp al, 2` while its dword
reads stay one piece) and s7a/s7b (one call in an `if` arm: one piece and a reload after the arm; the same call on every
path: two pieces, the first read an immediate).

**Try:** read which pick drops the constant (a `cs byteimm` or `dropped` line right after a `pick`) before looking for a
form near its reads: the cause is often a range far away that shares the constant's long first piece (a byte-sized
local for a byte-read constant). A natural statement that puts a call or high pressure on every path between two groups
of reads cuts the piece there in the first pass. VC6's cut (11-15-2027) is the same dataflow.
