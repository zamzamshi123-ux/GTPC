# 2026-12-04: (num1) osw.cpp's numbers named (#4452)

The fourth area of the leftover pass on #4452 (inventory on the issue): the PC OS layer.

## Done

- `win/win.h` names osw.cpp's constants: the device selection dialog and its controls (`IDD_DEVICE_SELECTION`,
  `IDC_*`; gta_sa.rc keeps its numbers), the subsystems listed (`MAX_SUBSYSTEMS`), the video modes offered (least size,
  the four aspect ratios, the spare video memory, the default 800 x 600 x 32, the least refresh rate and the "none
  yet" one), GetDirectXVersion's results (`DIRECTX_VERSION_*`), windowsVersion's values (`WINDOWS_VERSION_*`), a key
  message's extended and context bits and GetKeyState's down bit, the pads' axis range and the mouse state's size.
  All invented, marked `real name unknown`.
- osw.cpp uses them, and WinUser.h's own `SPI_SETFOREGROUNDLOCKTIMEOUT`, `SPI_SETSCREENSAVEACTIVE`,
  `SPI_SETPOWEROFFACTIVE`, `SPI_SETLOWPOWERACTIVE` and `SKF_TWOKEYSOFF` where it wrote their values.

## Decided

- `0x20a` stays, with a comment: it's `WM_MOUSEWHEEL`, which WinUser.h defines only for a later Windows than this file
  builds for (the name doesn't compile).
- WM_DEVICECHANGE's dbt.h values stay numbers with a comment naming them: the file doesn't include dbt.h.
- A comment at the top lists the rest left bare: CPUID's registers, the buffers, Windows' version numbers, one-off
  waits, the pads' scale and dead zone, CGamma's ramp, 32-bit image depths, and 1000 ms a second.

## Next

- The other areas in #4452's inventory.
