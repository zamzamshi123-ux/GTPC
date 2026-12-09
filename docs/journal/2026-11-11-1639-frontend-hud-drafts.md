# Frontend and hud drafts (#181, #185)

## Done

- `CMenuManager::CalculateMapLimits` (573c90), `CMenuManager::DrawWindow` (573ee0) and `CMenuManager::DisplaySlider`
  (576860) match, each by parentheses alone: added round CalculateMapLimits' right-hand sides and DrawWindow's first
  SetScaleLang argument, removed from DisplaySlider's rectangles (Android has them there).
- `CHud::DrawSubtitles` (58c250) went from 177 differing bytes to 43 with parentheses round one PrintString argument.

## Learned

- Parentheses work in both directions: try removing Android's redundant ones as well as adding new ones.
- AdditionalOptionInput's last 4 bytes (one sum's operand order near the top) depend on how much code the blip menu at
  the bottom has: deleting both of its unrolled strcpy loops flips it. Nothing local to the sum does.
- ProcessFileActions: `Int32 found_pack` moves the register choice (283 to 233 bytes) but bool8 is what the asm stores.
- DrawMissionTimers: cl keeps the constant 1 in ebp for the whole function, so the counter loop loses its
  CounterFlashTimer pointer register; the original uses immediates.

## Left

- Frontend: AdditionalOptionInput 4 bytes, ProcessFileActions 283, PrintMap 881, DrawBackground 1799.
- hud: DrawCrossHairs 93, ReInitialise 158, DrawSubtitles 43, DrawMissionTimers 874, DrawRadar 1023, DrawHelpText 1303.
