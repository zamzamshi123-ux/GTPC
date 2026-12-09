# 2026-12-04: Vulkan draws to a swizzled render target through a view without the swizzle (vk1, #4719)

**Found** with the Khronos validation layer on the user's laptop (the clang exe, x64, GTX 1050 and HD 630):
`VUID-VkRenderingInfo-colorAttachmentCount-09479`, a colour attachment with a non-identity swizzle. The 565 render
target (`rqTargetCreate`, `RQVKTexture.cpp`) is RGBA8 with a view whose alpha is `VK_COMPONENT_SWIZZLE_ONE`, so that
it samples an alpha of 1 as GL's `GL_RGB` texture does, and `BeginRendering` drew to it through that same view. A
colour attachment's view must have the identity swizzle.

**Fix** (`RQVK.h`, `RQVKDevice.cpp`): `CreateImage` makes a second view without the swizzle (`attachmentView`) for
a colour attachment whose view has one; `BeginRendering` draws through it, sampling still goes through the swizzled
view, and `DestroyImage` destroys both. Port code only.

**Checked:** validation runs on both GPUs report no 09479.
