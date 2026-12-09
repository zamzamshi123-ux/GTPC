# 2026-11-21: hdr, Sprite.h's Set6Vertices2D

**Done:** CSprite gets `Set6Vertices2D(RwIm2DVertex *, const CRect &, const CRGBA &, const CRGBA &, const CRGBA &,
const CRGBA &)` after the CRect Set4Vertices2D, without a body, as libGTASA's DWARF and Android's header declare it.
No unit of libGTASA defines it (Android's `defsites.py --all`) and this build has no code for it. Found with
`tools/header-pool.py Renderer/Sprite.h`.

**Count:** +7 in every unit that reads Sprite.h; the only count-fragile one is StencilShadows.cpp, whose 710d50 has
room to +11 (2026-11-21-1715's map). The float overload (cost 14) would take it past that, so it's left for a payment.
The full build matches.
