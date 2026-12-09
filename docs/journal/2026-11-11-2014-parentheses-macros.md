# Parentheses FAKEMATCHes as shared macros (fm16)

## Done

- #998: both CalcBlendRatio functions (66e710, 66edc0) take `UNK_MACRO_66E710(s)`, `((CMaths::Cos((s) * PI) * 0.5f) +
  0.5f)`, in place of the two statements.
- #759: `UNK_MACRO_591BD0(a)`, `(-(a) * 0.5f)`, at every negated half size in Interior.cpp: GetTileCentre (591bd0, its
  z too), PlaceFurniture (592aa0) and PlaceObject (5934e0). All three still match.
- #746: `UNK_MACRO_43EAF0(i)`, Android's `i * PI * 2.0f / 8.0f` with its product in parentheses, at all four Cos/Sin
  calls of FindValidTeleportPoint (43eaf0), in place of the angle local and `/= 8`.
- #1735: Android's own `DEGTORAD(x)` at entryexits.cpp's three spawn-heading conversions (GenerateAmbientPeds 43e8b0,
  TransitionFinished 4404a0), with no parentheses round `spawn`, and Android's `RADTODEG(x)` in LoadCarGenerator (537990).
- #1143: `UNK_MACRO_718A10(s, h)`, `(((s) * (h)) / 2.0f)`, in font.h for PrintChar's four rectangles and GetHeight.
- #1766 (two of its four left): `UNK_MACRO_49F040(i, n)` in fx.cpp for AddSparks, AddWheelSand and AddWheelDust;
  `UNK_MACRO_719840()`, `(RenderState.ScaleY * 17.0f)`, for PrintChar's and RenderFontBuffer's button symbol width.

## Learned

- `((s) * (h) / 2.0f)` folds into one multiply by 16 (428 bytes off in PrintChar); `(((s) * (h)) / 2.0f)` and
  `(((s) * (h)) * 0.5f)` both match every user.
- GenerateAmbientPeds no longer needs `(spawn)` once DEGTORAD is used at all three of the file's conversions.
- #1622's weapon x matches at all three users with a macro body in doubled parentheses, `((RsGlobal.screenWidth *
  0.17343046f))`, but not with single ones (4 bytes at +f04), so it isn't done.

## Left

- ScanBigBuildingList and GetClockTime (#1766), #628, #732, #898, #1188, #1594: each formula has one user in its file
  and module (ScanBigBuildingList's two are x and y of one statement pair), so no macro.
