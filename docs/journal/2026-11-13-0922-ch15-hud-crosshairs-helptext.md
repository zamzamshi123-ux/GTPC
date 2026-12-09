# 2026-11-13: ch15, hud.cpp: DrawCrossHairs matches, DrawHelpText from 0x20 bytes short to 3 bytes

**Done** (#185)

- `CHud::DrawCrossHairs` (58e020) matches, from 26 bytes. Three changes: `GetWeaponInfo`'s argument through
  `GetWeaponType()`; the offsets zeroed in each arm of the size test; the offsets declared at the function's top. The
  last two and the first two branches' older bent forms are FAKEMATCH #2197 (brackets: #1766). The third branch's
  brackets round HUD_X/HUD_Y came off.
- `CHud::DrawHelpText` (58b6e0) is a draft 3 bytes off with the original's size and registers (it was 0x20 bytes short):
  `fAlpha` passed to CRGBA and GetRGB with no `alpha` local, and the fade as `200.0f * (timer * 0.001f)`.
- `CHud::DrawRadar` (58a330) and `CHud::DrawSubtitles` (58c250): notes only (DrawRadar's comment has a read of how the
  original orders the roll's reads, the constructor and the fpatan). Android's declaration order in DrawRadar gives
  1079 bytes for 1085.

**Learned**

- An inline getter's result is a live range, and one more range in a block lifts the block's weight and every priority
  in it (docs/symptoms/2026-11-13-0922-an-inline-getters-*).
- A sum's order between one of C2's temporaries and a local goes by the local's pool, and a store in both arms counts
  twice in the frame (2026-11-13-0922-a-sum-of-*).
- A named byte local can be what keeps a zero register alive for a whole function (2026-11-13-0922-a-named-byte-*).
- The scheduler issues two nodes a cycle at most, never two x87 ones, and a `#615` takes a slot
  (2026-11-13-0922-the-scheduler-*).

**Decided**

- hud.cpp's HUD_X/HUD_Y stay macros of this shape: as inline functions, or with the scale through one, they fold
  constants and break matched functions.
- No single site of DrawSubtitles or DrawHelpText is written without the macro to move a pseudo-instruction: schd's
  23-byte form for DrawSubtitles stays out for the same reason.

**Next**

- DrawHelpText: the form that leaves a pseudo-instruction after the load of the shared `screenHeight / 448.0f` in the
  bar chart's y. DrawSubtitles' sites that want no outer bracket may be the same question from the other side.
- DrawRadar: what keeps ATan2's two parameters as stored floats over the vector constructor.
