# 2026-11-13: tools/frame-model.py proposed (fr1)

**Done:** sp1's scratch model of cl 13's frame packing and the script that reads the original's offsets off a draft's
diff, as one tool, `tools/frame-model.py` (`log`, `show`, `check`, `whatif`, `moves`, `original`), documented in
docs/decompiling.md's stack frame section. Nothing in the build uses it. It's built from the scripts
behind the two frame matches of #2166: ProcessEntityCollision came from sp1's scratch scripts, which `original` and
`whatif` now do (the original's slots, and which count had to change: vecNormal one fewer), and PointLights was read by
hand from the log (Range and Distance one more each).

**Learned**
- The list can be made again from the log's `frame refs` walk alone (a variable goes in after those no bigger, and
  each further reference moves it past those of its size with fewer): that gives the logged list for the functions
  tried, so `whatif` gets ties right (Range ahead of Multiplier at 8 each, as the compiler then did).
- The model's argument slots aren't right yet. Over the 234 functions with a frame in seven files' logs, letting any
  local with nothing live alongside take an argument's slot gives 204 logged frames, letting none gives 13 others, and
  17 have some locals there and not others (`CWeapon::DoBulletImpact`, `CPointLights::GenerateLightsAffectingObject`'s
  Multiplier not in pPointLightsTotal's slot though neither is live with the other). What cl checks besides the live
  sets isn't found: not the kind (locals and C2's temporaries both share elsewhere), the size or the convention.

**Decided**
- The tool says which of the two rules a function follows and warns when neither gives its frame, rather than
  pretending to more.

**Next**
- The argument-slot rule, from `10777084`'s first loop.
