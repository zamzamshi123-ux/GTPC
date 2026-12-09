# 2026-11-15: how cl 13 cuts a dropped constant into pieces, read from C2.DLL (constsplit)

**Done:** read cl 13's split of dropped ranges in C2.DLL (copy in ida/constsplit): the driver 1074d99c, the per-block
sets 1074d365, the liveness and availability dataflow 1074dc23, the cross-block union-find 1074d5fb, the per-block
rewrite 1074e41d, where the kill points (kind-28 tuples, opcode 709) come from (107244a6 in colour_build_interference,
1074ea54 after a pick) and the byte-constant rewrite 107794c1. Wrote a hook kit that logs every piece (block entry and
exit pieces, reads, reloads, immediates, kills, byte rewrites) and a script that follows one range through all of its
passes. Checked on tiny cases s1, s2, s6, s7a and s7b, then on CamControl (527fa0) and AddAudioEvent (4dd4a0).

**Learned:**
- Same dataflow as VC6's: a piece is joined across an edge where the value is available on some path in and live out;
  a block keeps one piece unless it defines the range; a last read with no piece is an immediate or a memory operand,
  any other read with no piece starts a reloaded piece.
- Cuts happen only at kill points on every path: calls or instructions where as many ranges are live as there are
  registers, and the boundaries C2 adds after each pick. A constant has no def, so its first piece runs from its load
  block to its last read and is trimmed pass by pass.
- New: a byte-read constant left with no free register has its byte reads turned into immediates at once (107794c1).
  Both CamControl's `cmp cl, 2` (the original's `cmp cl, bl`) and AddAudioEvent's lost zero go through it: a byte-sized
  local or a local constant takes ebx while the constant's piece still spans it.
- CamControl: 2's piece reaches the tail until pass 3, where JustGoneOutOfObbeCam takes ebx. Android's nested-if form of
  the ObbeCam test gives identical code; an `int` probe for the bool doesn't fix the train test (other byte ranges take
  ebx). No backed form found; the stubs 509860, 509880, 509890 and 5098e0 stay in asm.

**Next:** follow 2's piece in the original's terms: which kill on every path separates the train test from the tail by
pass 3. The region kills of 1074ea54 (count of dropped ranges >= 3 and a function of 100+ blocks: kills at the
boundaries of block regions) are the least understood part.
