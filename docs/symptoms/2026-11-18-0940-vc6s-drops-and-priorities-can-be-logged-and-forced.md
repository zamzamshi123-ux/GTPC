# VC6's drops and priorities can be logged and forced

Family: tools

**Symptom:** a VC6 draft's colour log names the ranges that end up in the wrong registers. It doesn't say which
ranges were dropped together (VC6 prints no `dropped` line), which split path took them, or whether a different
colouring order would be enough.

**Try:** hooks on a scratch copy of the logging VC6 C2 (patch-c2.py's output), read in its allocator (hd35,
2026-11-18). Judge only by the stock build afterwards.
- *Forcing:* every list VC6 colours from goes through one sorted insert, `10708a6e` (`ecx` = the range, `edx` =
  the list; its first six bytes are `push ebx; mov bl, [ecx+5]; mov eax, edx`). It reads the priority at `+0Ch` and
  the order at `+44h`. Range numbers (`+1Ch`) are reused across rounds, so match a range by its number and by which
  insert of that number it is. A range's pieces keep its symbol (`[range]`). That's how a constant's pieces can be
  followed, though they all print `tv0`.
- *Drops:* `10743bda` (`ecx` = the function, `edx` = the set dropped at once) splits the set one by one through
  `107453f8` when it holds fewer than 3 ranges, or when the function has fewer than 100 blocks (`107ad5b8`).
  Otherwise it groups them. Walk the set with `1070684e` (`ecx` = the set, then 0 for the next, -1 at the end) and
  `1070885c` (a number to its range).
- *Regions and kills:* `10745670` (`ecx` = the range, `edx` = the block; `+1Ch` and `+20h` are its first and last
  tuple, `[t]` the next) grows a region. `1074527d` (`ecx` = a tuple, `edx` = the range number) puts a kill after a
  tuple. A tuple's line is its word `+10h` plus the function's `+24h`, through `10717fc9`.

On 759790's if/else form, the logs showed which ranges dropped together. currentAttempt and bestOffset drop in
different rounds, in sets of 11 and 17, and never go through the one-by-one path. A greedy search over forced
priorities brought the draft from 85 / 40 to 70 / 25, but no further. The zero's pieces had no positive weight at
the pass top, so what's left is in the split, not the colouring order.
