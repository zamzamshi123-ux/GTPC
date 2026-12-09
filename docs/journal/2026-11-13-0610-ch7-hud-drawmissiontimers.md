# 2026-11-13: hud.cpp's DrawMissionTimers (ch7)

**Done** (#185): `CHud::DrawMissionTimers` (58b180, 1,376 bytes) matches and is accepted. It's PC-only code, written
from the asm (Android draws its timers with a widget), so there was no text to compare with.

- The counters' loop index is `UInt16`, as the first loop's already was: the original has two walking pointers and a
  count of 4 on the stack beside the index. That took 137 lines of diff to 67 and fixed the frame's size, the register
  pushed round the loop and the constant 1 the draft kept in ebp.
- Each key's text goes in a local before `PrintString` (the original calls `CText::Get` before any part of the x
  argument), and the loop has a reference to its entry (the order of the two pointer increments).
- `CHud::DrawHelpText` (58b6e0) is not closer, but its comment now has the allocator's reason for the zero register:
  the zero's range needs a byte register and holds ebx against everything coloured before it. `alpha` is a `uint32`
  there now, as the original zero-extends it once into ebx.
- `DrawRadar` (58a330), `DrawSubtitles` (58c250) and `DrawCrossHairs` (58e020) are as #2139 left them. `DrawRadar`'s
  diff moves with declarations later in the file (97 lines on main, 115 with this pull request's two locals and one
  reference in `DrawMissionTimers`), so part of what it has left is count-fragile.

**Learned** (docs/symptoms/2026-11-13-0610-*): a down-count kept apart from a loop's index says the index is 16 bits.

**Decided:** no FAKEMATCH tag for the text local or the entry reference: there's no Android text for this function,
`DrawScriptText` fetches its text the same way, and the binary's call order is the evidence.

**Next:** `DrawRadar`: the original evaluates `ATan2`'s two arguments (both `FindPlayerVehicle` calls, the up vector's
first, then the loads), constructs `verts`, and only then does the `fpatan` from the two spilled values, which no
order of the two declarations gives. `DrawHelpText`: a form where the zero's range has no byte uses.
