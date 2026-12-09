# 2026-12-04: (num4) the climb probe's sphere layout explained (#4452)

TaskJumpFall.cpp's integers left are mostly the climb col models' sphere subscripts (each sphere's subscript is
also its surface and piece number), the piece types ScanToGrabSectorList tests, and the fall directions.

## Decided

- Comments, no names: a name per sphere would be 51 invented names for what the subscript already is. CreateColModel
  now says that each subscript is the sphere's piece number, read back by ScanToGrabSectorList (whose comment already
  gives the climb model's columns); the fall directions (0 front, 1 left, 2 back, 3 right) in
  CTaskComplexFallAndGetUp's constructor and CalcFall's shuffle; the blood footprints' shadow.
- Comments only. Same bytes.

`tools/bare-literals.py` doesn't see block comments, so TaskJumpFall.cpp's count stays at 339.
