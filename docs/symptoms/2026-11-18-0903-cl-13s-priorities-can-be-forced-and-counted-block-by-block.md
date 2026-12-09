# cl 13's priorities can be forced and counted block by block

Family: tools

**Symptom:** a draft whose colour log says which ranges are a few priority points short (a `node` line coloured after
the one that takes its register), but not whether those are all that's wrong, nor in which block the points are
missing. cl 13's logging C2 has no `block`/`uses`/`live` lines, as VC6's has.

**Try:** two small hooks on a scratch copy of the logging C2 (patch-c2.py's output), both read in cl 13's
`P2\color.c` (hd35, 2026-11-18). Judge only by the stock build afterwards.
- *Forcing:* every list the allocator colours from is built by one sorted insert, `107270f9` (`eax` = the range,
  `edi` = the list; called by `107255fd` for the first colouring, `1074ea3c` and `10722f07`), which reads the
  priority at `+0Ch` and the order at `+44h`. A jump at its first six bytes (`mov dl, [eax+5]; and dl, 0FEh`) to code
  that, for the function wanted, sets those two for a range number (`+1Ch`, the `id` of the `node` line), taken from
  environment variables (wine passes them), forces a colouring with nothing else changed. On 6513a0's plain-getter
  base (67 lines off) three priorities forced (9 -> 13, 12 -> 13, 30 -> 31) gave 0 lines and 0 bytes off, which
  proved those three were all it lacked; one of them a point short left 7 or 10 lines.
- *Counting:* the priority pass's block loop at `10725dc4` has `eax` = the class's ranges referred to in the block,
  `[esp+24h]` = the loop factor and `[esp+20h]` = the block (`+1Ch` its first instruction, `+20h` its last; an
  instruction's line is word `+14h`, through `10763457`). Each range referred to adds `refs * weight` at `107258b9`
  (`eax` = the range, `[eax+18h]` its refs, `edx` the weight) or `107258d8` (one in the live list), and each range
  live through it unreferred to loses the weight at `10725e0c` (`sub ecx, edx; mov [eax+0Ch], ecx`). Logged with the
  block's source lines, the sum per range is the `node` line's `prio`, so it says which block a point must come from:
  6513a0's water pointer is 4 + 4 in its select's two arms, 4 in its use block and -3 for the GetRight select it
  lives through, so it needs one more range in each arm.
