# 2026-11-16: gload, locals initialised from a global checked against libGTASA's load rows

**Done:** a sweep of matched game functions for locals initialised from a global: a static member, an extern global,
a path through one (`TheCamera.Cams[...]`), or a static getter that only returns one (`CTimer::GetTimeStep()`). There
were 1482 such sites in 597 functions. The files open fleet work is in were left out: #2824's nine, Camera.cpp,
Automobile.cpp, WaterLevel.cpp, the audio files, TaskPlayer.cpp and TaskCollisionResponse.cpp. I ran `tools/line-diff.py`
on the other 493 functions and looked for each declaration line in a `split`, `merge` or `moved` hunk. 301 of our texts
compile in Android's file. For 128 that don't, I diffed Android's own text instead. Each local was also looked up in
`locals.py`: 45 aren't in the DWARF under that name. Three functions changed, all byte-exact with no tag:

- `CGameLogic::StopPlayerMovingFromDirection` (441290): `CPlayerPed *pPed = CWorld::Players[Player].pPed;` isn't in the
  DWARF, which lists only pPlayerPhysical (865), DotPr and Speed. libGTASA's load of `Players[Player].pPed` is at
  869:30, on the `if` line, and there's no row on 865. So the original read the global at each use, as Android's text
  does, and declared pPlayerPhysical bare. That form matches.
- `CTimeCycle::CalcColoursForPoint` (5603d0): the DWARF has no OldType or NewType. Android reads
  `CWeather::OldWeatherType` and `NewWeatherType` in the CColourSet constructors and the switches. With those reads,
  and the PC-only stores to unk_b7cb20/24 reading the globals too, it matches.
- `CRunningScript::ProcessCommands1800To1899` (46d050), case 1870: `const int iNumFriends = ScriptParams[2];` is the
  DWARF's `iMaxNum` under another name. The case block declares `iPedID` (3356), `fDist` (3357) and `iMaxNum` (3358),
  and ScriptParams[2]'s load row is at 3358:25, ahead of GetAt at 3360. Android's read at the call breaks the bytes:
  the asm loads [2] into esi before the GetAt call. The DWARF's three locals match.

**Learned:**

- A local missing from the DWARF under our name can still be the DWARF's under another (fm6's and inlcheck's caution).
  Check the declarations on the lines round the global's load row before calling the local invented. In 46d050 that
  turned a would-be tag into a backed form.
- Script case blocks in libGTASA's DWARF declare a const local for each ScriptParams read that Android's text dropped.
  The asm can need them when a read comes before a call.
- Most of the 1482 sites are backed: the DWARF lists the local with a location on our line. Most `split` hunks on a
  declaration are line pairing, or a load CSE'd with an earlier line's read of the same global.
- `CPostEffects::Fog` (704150) is where Android's text and the original differ, not ours: GetTimeStep is inlined at
  5783 (the `+=`), fFadeSpeed (5772) has no location, and ours already reads at the use.

**Next:** the reverse check in script*.cpp. Where our case text reads ScriptParams at the call, compare it with the
DWARF's block locals and the load rows. The full table is in the agent notes (gload.txt).
