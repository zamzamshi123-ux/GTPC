# 2026-12-04: Vulkan's deletes between frames wait for the frame just submitted (vk1, #4719)

**Found** on the user's laptop (Windows 11, GTX 1050 + HD 630), running the clang exe's Vulkan renderer (Win32 and
x64, `modern.py --link --opt --fixes`) with the Khronos validation layer (Vulkan SDK 1.4.363, x64 only: the SDK on
the laptop has no 32-bit layer). On both GPUs, in the menu and in grove-noon:

- `VUID-vkDestroyImageView-imageView-01026`: a view destroyed while a submitted command buffer still used it;
- `VUID-vkDestroyBuffer-buffer-00922`: the same for buffers.

The first Win32 start on the HD 630 (a fresh pipeline cache) also ended in `vkQueueSubmit failed
(VK_ERROR_DEVICE_LOST)` right after the start-up's change from 640x480 to 800x600 (the CRT's "Runtime Error" box from
`Check`'s abort). It didn't happen again in 2 later cold starts, so it's a race, and this is its likeliest cause.

**Cause.** `DeferRun` queued a delete in `frames[frameIndex]`, whose `BeginFrame` runs it after that slot's fence. But
`Present` advances `frameIndex` as soon as the frame is submitted, and the next frame's `BeginFrame` only runs at its
first command. Anything destroyed in between went into the next slot and was destroyed at its `BeginFrame`, after the
fence of the frame before, while the frame just submitted, which used it, could still be on the GPU. `Present`'s own
`MakeBackBuffer` after a mode change (the old back buffer's colour and depth images and views) is in that window, and
so are the textures and buffers the game deletes after its swap.

**Fix** (`RQVKDevice.cpp`): between frames (`recording` false) a delete goes to the slot of the frame just submitted,
so it runs after that frame's fence. Port code only; nothing in `src/`.

**Checked:** with this fix, the x64 validation runs on both GPUs (grove-noon and the menu) report neither error (0
errors, 0 warnings, together with #5141-#5143), and 3 more Win32 starts on the HD 630 and the Win32 GTX 1050 matrix
(menu and five scenes, on D3D9 and Vulkan) had no device lost.
