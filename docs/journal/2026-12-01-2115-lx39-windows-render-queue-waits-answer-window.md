# 2026-12-01: the clang Windows exe's waits on the render queue answer the window (lx39, #4763)

Reported from win1's runs on the user's laptop (#4762): the clang exe's OpenGL draws the menu on the GTX 1050, then
after "Start Game" never reaches gameplay, spinning at 100% CPU without crashing; Vulkan on the HD 630 never reaches
the menu. D3D9 on both, OpenGL on the Intel and Vulkan on the NVIDIA start.

**Not reproducible under wine** (llvmpipe and lavapipe): this commit's base exe goes from OpenGL's menu to gameplay
(grove-noon's alley, CJ and the bike) with Return through the menu, as does Vulkan.

**What the two failures share:** each is a present from RWMBR's render queue thread to a window the main thread owns.
osw.cpp makes the window on the main thread, and the queue's thread calls `SwapBuffers` or presents the Vulkan
swapchain; meanwhile the main thread waits for it (`RenderQueue::Flush` and `Finish`, at least once a frame) in the
Win32 `OS_SemaphoreWait`, a plain `WaitForSingleObject(INFINITE)`, which answers no message. Windows drivers may send
the window a message from the presenting thread and wait for the answer (fullscreen and flip-model handling, a
subclassed window procedure); then each thread waits on the other. D3D9 presents on the window's own thread, so it
can't. The Linux port's waits read the window system's events every 100 ms (#4742); the Windows form did nothing.

**Reproduced under wine** with a scratch-only `SendMessageA(window, WM_NULL, 0, 0)` before `SwapBuffers` in
`window_win32.cpp`'s `PortWindowSwap`: the game hung at its first loading screen, the main thread's stack
`OS_SemaphoreWait` (rwmbr_os.cpp:87) <- `RenderQueue::Finish` <- `RwRasterShowRaster` <- `RwCameraShowRaster` <-
`psCameraShowRaster` <- `CLoadingScreen::DisplayPCScreen`, forever (winedbg on the PDB). With the fix and the same
scratch line, it plays (gameplay at 2.5 minutes).

**Fix:** the Win32 `OS_SemaphoreWait` and `OS_ThreadWait` wait with `MsgWaitForMultipleObjects(..., QS_SENDMESSAGE)`
and, when a message was sent, dispatch only sent messages (`PeekMessageA(PM_NOREMOVE | PM_QS_SENDMESSAGE)`), so posted
input stays for `MessageLoop`. A port adaptation in port/ (no GTA_PORT/GTA_FIXES switch: src/ is unchanged).

**Checked under wine** (the exe without the scratch line, OpenGL and Vulkan via lavapipe, Return through the menu):
both reach gameplay. Whether it was the laptop's hang needs a re-test there: wine's drivers send no such message, so
nothing here can show the NVIDIA hang itself.

The run's other findings went to their own issues: #4766 (OpenGL on the HD 630, white boxes in the GDI capture), #4767
(D3D9 at 640x480), #4768 (RWMBR's full screen doesn't change the mode; `PortWindowSetVideoMode` has no caller on
Windows), #4769 (`RwGrabScreen` black on OpenGL/Vulkan).
