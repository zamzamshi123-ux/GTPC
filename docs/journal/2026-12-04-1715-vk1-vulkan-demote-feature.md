# 2026-12-04: Vulkan enables shaderDemoteToHelperInvocation for the precompiled SPIR-V (vk1, #4719)

**Found** with the Khronos validation layer on the user's laptop (the clang exe, x64, GTX 1050 and HD 630):
`VUID-VkShaderModuleCreateInfo-pCode-08740`, "SPIR-V Capability DemoteToHelperInvocation was declared" without the
feature. The Windows exe's SPIR-V is compiled at build time by `tools/vkspirv.py` with `glslc
--target-env=vulkan1.3`, and SPIR-V 1.6 turns GLSL's `discard` (the alpha test) into `OpDemoteToHelperInvocation`.
The device was opened with `dynamicRendering` alone among Vulkan 1.3's features. (The Linux port's run-time shaderc
compiles for its default target, which keeps `OpKill`.)

**Fix** (`RQVKDevice.cpp`): `shaderDemoteToHelperInvocation` is enabled too. It's required of every Vulkan 1.3
device, and the backend takes only those. Port code only.

**Checked:** validation runs on both GPUs report no 08740.
