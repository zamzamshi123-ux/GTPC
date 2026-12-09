# 2026-11-12: RenderWare FAKEMATCH retries under VC6 (fmrw)

Ten matched-code cleanups retried with whole-file variants (`try-func <unit>`, each one also showing any neighbour that
breaks). One closed:

- #1934 `RtBMPImageWrite` (7ce990, rtbmp.c): `noClrUsed` and `noClrImportant` both declared in BMPWriteInfoHeader's
  24-bit branch now match (the issue had that placement a slot short; the file has changed since). Same names in that
  branch (`clrUsed`/`clrImportant` as block locals) match too; reusing the function-level ones is 48 bytes off, the
  palette branch's locals moved into its block 26.

Left, with what else matched (all still workarounds):

- #459 CameraUpdateZShiftScale: no `if` form gives `sub ecx, 2` (Android's if/else, `!=`, `== rwPERSPECTIVE`, both
  planes loaded before the test); in the switch, `1.0f / (camera->farPlane)` matches (added to symptom 0623). Loading
  both planes ahead of an `if` makes the body small enough for VC6 to inline it into its callers.
- #496 `_rwSListToArray`: `cpNew = sList->listElements = NULL;` and `cpNew = sList->listElements;` after the store
  match; reading `listElements` once after the whole if/else is 46 bytes off.
- #523 `RpUVAnimKeyFrameStreamGetSize`: three statements (`size = 4; size += call; size += frames`, either of the
  first two first) match; every single expression (casts, orders, brackets) is the same 14 bytes off.
- #446, #529, #1877, #1936, #1937, #563: Android's or the SDK's form tried with the usual statement-level variants;
  nothing new matched (details on each issue).
