# credits_overlay.cpp

#160. `CCredits::PrintCreditText`, `PrintCreditSpace` (`sub_5A87C0`) and `RenderCredits` match, in
`src/Game/Renderer/credits_overlay.cpp`. `RenderCredits` is 28 KB of 600 `PrintCreditText` calls and 108 inlined
`PrintCreditSpace`s; its body was generated from the asm (string labels resolved to their bytes in `asm/rdata`), and
matched first time. It's Android's list without the 25 lines of the `CREWD*` block Android adds after `CRED545`.

`PrintCreditText` differs from Android: no `CFont::GetHeight`, but fixed 20-pixel margins, `SetScale` with both scales,
and each side of `screenHeight + PixelsDown` converted to float on its own.

The other 15 aren't this file's. `CCredits::Render` (`53d5b0`) is inline on PC: `Idle`, `FrontendIdle` and
`Render2dStuffAfterFade` inline it, and this copy sits among main.cpp's functions with `sub_53D5D0` and `sub_53D5E0`, two
bare `ret`s, so they're main.cpp's (#161). `sub_5AF900` to `sub_5AFA40` (twelve setters, a `strcmp` and a `strncmp`
thunk) come right before `FindCutsceneAudioTrackId` and nothing references them: the next file's inline copies. All stay in
asm.

`font.h` is PR #643's, plus `SetCentreSize` where PR #666 has it. `Camera.h` gets `m_WideScreenOn` (0x3d) and
`DrawBordersForWideScreen` in PR #689's form.
