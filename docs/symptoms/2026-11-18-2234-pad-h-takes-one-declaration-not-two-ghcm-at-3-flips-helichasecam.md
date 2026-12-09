# Pad.h takes one more declaration, not two: gHCM at 3 flips Process_DW_HeliChaseCam

Family: locals

**Symptom:** two body-less, parameterless `CPad` declarations (`GetLeftArrow`, `GetRightArrow`, for
`CMenuManager::UserInput`, #811) and the build stops matching at `Process_DW_HeliChaseCam` (51a740) only. `il-dump.py
src/Game/Core/Camera.cpp` reads gHCM at 3 (TheText 28, gHandShaker 39, BUSTED 49), outside its 0-2 / 7-19 window; each
declaration moves all four by one. One declaration (gHCM 2) matches everywhere.

**Try:** count the symbols before adding a pair to Pad.h. The other window doesn't help on e506303ac: Pad.h shifts of +6
and +8 (Android's `GetLeftArrowJustUp`/`GetRightArrowJustUp` and the mouse `...JustUp` declarations) flipped
`Process_DW_BirdyCam` (51b850), `ConstructStatLine` (55b00f) and, at +6 and +8, `GetControllerSettingTextKeyBoard`
(52fe10); +7 still flipped 51b850 and Stats. So only the declaration Android has went in.
