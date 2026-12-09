# 2026-11-16: CVehicle::FlyingControl matches (g6d)

**Done**
- `CVehicle::FlyingControl` (6d85f0) accepted, 1 -> 0, on top of #2880 (merged into the branch), FAKEMATCH #2881.
- The last difference was the fmul after MagnitudeSqr. libGTASA's 3622 has the inner `*` at 49 and the outer one
  at 66, so its text multiplies MagnitudeSqr() by fRudderForceMag first and then by fRudderForceMag again; Android's
  `f * (MagnitudeSqr() * f)` doesn't fit those columns. Written without the bracket, there's no `#615` node between
  the two fmuls, and the second one issues ahead of `mov eax, [edi+8]` as in the original.
- Dropping the bracket also took one node from the capped Dodo region (r10) and two temporaries from the tv
  numbering (32 off). One bracket put back elsewhere in r10 restores both. Eight of twelve sites were exact; the one
  kept is round libGTASA's `-1.0f * DotProduct(...)` in the first angle of attack (tagged: 3617's columns leave no
  room for it). Both angles of attack now use libGTASA's `-1.0f * DotProduct(...) / Magnitude()` order, which is
  neutral in the bytes.
- #2881 covers all four invented parts: #2880's dead probe and Min bracket, the Dodo bracket, and fLimit (in
  neither Android's text nor the DWARF; without it 7 off).
- The long draft notes are condensed into one comment on PC's forms; the full history stays in git.

**Learned**
- A `#615` between two fmuls competes with the integer loads that follow a call, and a load carries the memory-read
  flag's 32 height units, so the bracket's node almost never wins (docs/symptoms/2026-11-16-1734-...).
- `try-func --accept` wrote four bogus CRT alias rows (`__ftol2,__floor_pentium4 + 272`, `__CIpow`, `__CIasin`,
  `__CIacos`) since the CRT comes from LIBCMT (#2877); no other unit has such rows, so they were dropped and the
  build still matches.

**Next**
- #2881: a backed source for the early temporaries the probe stands in for, the Min region's node and the Dodo
  region's node and two temporaries.
