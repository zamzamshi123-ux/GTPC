# 2026-11-14: DWARF notes on the drafts skipped as zyqvolt's (solo16)

**Done:** after #2381 (GetPositionRelativeToCamera), read the original's DWARF and line table for the rest of the
Audio, WaterLevel, Sprite, Events and script drafts, ranked by the masked diff. None matched. These drafts get notes:
- `CWaterLevel::SplitWaterTriangleAlongYLine`: SplitPointX and I written as the original's columns give them
  (`X2 + ((X1 - X2) * ...) / ...`, `float(SplitY - Y1) / (Y3 - Y1)`), checked against r15c clang. They compile the same.
  `Y1 < Y3` for the outer test would be 0x10d4 bytes against 0x1110, but mobile compares Y3 with Y1, so it isn't taken.
- `CAEPedAudioEntity::Service`: bOnBike's location list says it is set true at the start of the vehicle block. That
  compiles the same.
- `CInformGroupEventQueue::Add`: the line table's nesting (free-slot test as an else-if with a nested slot test, the
  rest after the exit) is worse here.
- `CAEPedSpeechAudioEntity::AddSayEvent`: no CurrentContext local in the DWARF, but Android's ternary is worse.
- `CSprite::Set4Vertices2D` (70e1c0): `const float` locals compile the same.
- `CWaterLevel::RenderWakeSegment`: the Floor calls are a statement of their own. That compiles the same.
- Comments on #1118 and #1273 with what the location lists show (docs/symptoms/2026-11-14-0340-*).

**Learned:** location lists identify the variable in merged code. For drafts whose PC code has no Android
counterpart (StencilShadows.cpp's three, AEBankLoader's two, AEWMADecoder, AudioFileQT's GetMovieMedia), this method
doesn't apply.

**Next:** ProcessCommands1100To1199's pickup case still needs operator- to inline with the call's temporary
(`vecDiff = aPickUps[i].GetCoors() - vecFirst;`, which the DWARF confirms: no Coors local).
