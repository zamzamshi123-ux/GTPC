# 2026-11-13: TimeCycle.cpp's CalcColoursForPoint (ch6)

**Done** (#171): `CTimeCycle::CalcColoursForPoint` (5603d0, 4,880 bytes) matches and is accepted (FAKEMATCH #2132).

- The draft was 3057 bytes off, all of it around the underwater colours: the original copies twelve members of the
  underwater result onto themselves, which no written-out copy kept. They're products with `DarknessMult`, the
  `const float` of 1.0f that Android's text declares in that block and never uses: `UnderWater.m_nSkyTopRed *=
  DarknessMult;` and so on, six sky colours and six ambient ones. It matched on the first compile.
- With that, two of the draft's three frame workarounds weren't needed and are gone: the result is Android's own
  `CColourSet UnderWater;` again (the draft reused OldWeatherNewTime), and `Int32 sample = extraSample;` is removed.
  The third stays and is tagged: `Int32 BottomRed` for the box's sky bottom red (20 bytes off without it).

**Learned** (docs/symptoms/2026-11-13-0504-*): a member copied onto itself in memory is `x *= 1.0f` (or the like) with a
named constant, and Android's unused declaration is where to find it.

**Decided:** the twelve products aren't tagged. Android's text has the constant and nothing that uses it, and this
binary has the twelve self-copies and nothing that makes them: each explains the other.

**Next:** the chunk's only function left is `GetPerformanceTime` (5617a0, 32 bytes), which has no source here yet.
