# The HUD's player info

## Done

- `CHud::DrawPlayerInfo` (58eaf0, #185) matches. zsrv's draft was 4 bytes off, in the ammo's x for both players.
- The clock's hour and minute statics have alias rows now.

## Learned

- The ammo's x is the weapon icon's x plus half its width. The original computes `RsGlobal.screenWidth * 0.17343046f`
  first, then `HUD_X(32.0f)`, and cl puts `HUD_X(32.0f)` first, whichever way round the sum is written. Doubled
  parentheses round the product, `((RsGlobal.screenWidth * 0.17343046f)) + HUD_X(32.0f)`, give the original's order.
  That's a FAKEMATCH, #1622.
