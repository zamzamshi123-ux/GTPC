# 2026-12-01: Windows clang exe: OpenGL and Vulkan on the GTX 1050 and HD 630 after #4772 (win1, #4763, #4766)

**Done:** I rebuilt the clang exe from #4772's head (366daf5b4) with Vulkan and the scene hook, and re-ran it on the
user's laptop. Each run had a 90 s cap and no retry, and a stack sampler was ready for a hang (`stacks.exe`, dbghelp
plus a minidump, kept in the scratchpad). On both GPUs, OpenGL and Vulkan reach the menu and grove-noon's ready
marker: the OpenGL hang after Start Game on the GTX 1050 and the Vulkan start on the HD 630 (#4763) are gone. The
HD 630's GDI white boxes (#4766) show with Vulkan as well, so they aren't GL's. Details are in docs/linux-port.md,
Real Windows results.

**Left:** #4766 by eye on the laptop's panel; #4768 (no mode change; the GL menu's capture is offset right);
#4767 and #4769 are unchanged.

The laptop was left as found (C:\gtasa-test only; the game's user folder and registry key, written by the runs, were
exported there and removed).
