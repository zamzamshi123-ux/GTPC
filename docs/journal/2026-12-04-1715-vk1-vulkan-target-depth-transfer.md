# 2026-12-04: a Vulkan render target's depth image can be cleared by a transfer (vk1, #4719)

**Found** with the Khronos validation layer on the user's laptop (the clang exe, x64, GTX 1050 and HD 630):
`VUID-vkCmdClearDepthStencilImage-pRanges-02659`/`-02660` and `VUID-VkImageMemoryBarrier-oldLayout-01213`.
`rqTargetCreate` (`RQVKTexture.cpp`) clears a new target's own depth image with `vkCmdClearDepthStencilImage` in
`TRANSFER_DST_OPTIMAL`, but the image was made with `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` only. Drivers
accepted it; the spec doesn't.

**Fix:** the target's depth image also has `VK_IMAGE_USAGE_TRANSFER_DST_BIT`. Port code only.

**Checked:** validation runs on both GPUs report none of the three.
