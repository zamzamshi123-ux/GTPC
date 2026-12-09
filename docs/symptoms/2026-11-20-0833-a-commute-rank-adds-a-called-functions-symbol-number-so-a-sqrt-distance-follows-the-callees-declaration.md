# A commute rank adds a called function's symbol number, so a Sqrt distance follows the callee's declaration

Family: locals

**Symptom:** two GetPosition() pointers of a Sqrt distance swap stack slots (`[esp+14h]`/`[esp+1ch]`), and the only
lever that seems to work is a numbering probe in the function (#2674's KeepIt), but under another precompiled header
the probes stop working and no pad, header or probe subset brings it back. Seen in `CCarAI::UpdateCarAI` (41da30) under
the real precompiled header: 41ebc3 (SLOWLY_DRIVE_TOWARDS_PLAYER_2), 41f137 (APPROACHPLAYER_CLOSE) and 41f788 (ESCORT
close), the three distances of the form `(FindPlayerCoors().x - pVehicle->GetPosition().x) * (...)`.

**What it is** (carai, logging C2 on carai.cpp under the empty and the real header, 2026-11-20):
- In the x term's `commute ... mul (paren (sub [(op654 label (op606 &$T…) (op606 #-1) ...)+0] [$T…$3607+0])) R1
  (paren (sub ...$3608...)) R2` the higher rank goes first. The low 16 bits of R1 and R2 are each a constant, plus
  0x4000 times the GetPosition() temporary's C2 number (#2674's mod 4), plus the symbol number of the called function,
  FindPlayerCoors (il-dump's number: 11589 under the empty header, 15667 under the real one, 0x0fee more, the same
  0x0fee every `op654` node of the function moved by). When one rank wraps past 0xffff and the other doesn't, the pair
  swaps, and the frame's slots follow.
- So each such distance is right for a band of FindPlayerCoors's number: whatever is declared ahead of player.h's
  `FindPlayerCoors` in the unit moves it, and nothing else does. Pads at the top of a unit move it too, one each.
  Under the empty header the KeepIt text matches with 0 to 416 more symbols ahead of it and Android's text, without the
  probes, with 967 to 3862 more, except 1594 to 1660 (`sweep.py`, pads of `extern int` ahead of the unit). The real
  header puts 4078 more there, so neither text matched. Streaming.h alone puts 598 more there, and realpch's cuts of
  120 or more CStreaming declarations (182 symbols or more) brought that back under 416 for the KeepIt text.
- Moving the probes moves the bands by 0x4000 per held number: with three held numbers more just before
  SLOWLY_DRIVE_TOWARDS_PLAYER_2 and without the DO_DRIVEBY and ESCORT probes, the three distances are right under the
  real header (FOLLOWCAR_CLOSE as the place left SLOWLY_DRIVE_TOWARDS_PLAYER_1's 2 bytes). So a probe retune would
  "fix" any count, and stays a FAKEMATCH, as #2674 said.

**Try:** find the call in the commute line (`op654 label`), then move the callee's declaration, not the function's
temporaries. Android's carai.cpp lists its includes sorted by path, so its order isn't evidence there and is free. In
carai.cpp, `#include "../Core/player.h"` right after `carai.h` gives FindPlayerCoors 13843 under the real header (2254
above the empty header's 11589, with the header's payment of 6 and ColStore.h's bodies), and Android's UpdateCarAI
matches with no probes, which closes #2674. Keep the band in view when a header ahead of player.h in carai.cpp grows:
`tools/il-dump.py src/Game/Control/carai.cpp --grep FindPlayerCoors@` has to stay in 12556-15451, outside
13183-13249, so there's room for about 1600 more symbols ahead of it and about 590 fewer.
