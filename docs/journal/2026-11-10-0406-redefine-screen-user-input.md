# CMenuManager::RedefineScreenUserInput (#182)

**Done:** `CMenuManager::RedefineScreenUserInput` (`57ef50`) matches in Frontend_PC.cpp, where Android has it and
where its neighbours (`DrawControllerBound`, `DrawControllerSetupScreen`) are, though functions.csv files it under
Frontend.cpp (#181). It's Android's, with PC's keyboard: `NewKeyState.kUP`/`kDOWN` for the arrows, the analogue stick
(`GetAnaloguePadUp`/`Down`) as well as the d-pad, and Return only when `m_field30` is negative. `max_list_items` is a
switch on `RedefiningControls` (cases 0 and 1, as the asm's `sub eax, 0; je; dec eax; jne` has it), with
`if (!m_ControlMethod) 22 else 28`: the other order gives `sete` where the original has `setne`. The `*GoBackOneMenu`
block tests `MenuIsAbleToQuit` first.

Pad.h gains Android's `GetBackspaceJustDown`, as the original reads both key states after one `GetPad`. That one
declaration flips Stats.cpp's #1259 pad: with it the build differs in 3 bytes in Stats.cpp and `try-func.py --all`
(against a build of main) fails only `CStats::ConstructStatLine`. The pad is left for the maintainer to re-tune.

**Next:** nothing else of #182 is in asm but `CentreMousePointer`'s draft.
