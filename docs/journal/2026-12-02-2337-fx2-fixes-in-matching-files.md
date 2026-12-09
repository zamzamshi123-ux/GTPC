# 2026-12-02: --fixes reaches fully matching files (#4851)

**Done.** `build.py --nonmatching --fixes` (ld and `--link7`) and `link7.py --nonmatching --fixes` define `GTA_FIXES` in
every compile of `src/` (`build.compile_defines`), not only in the NONMATCHING compiles of files with a draft, so the
fixes in fully matching files (weather.cpp's #4799, World.cpp's #4843, the AE*.cpp ones...) are in those exes. Checked:
the `--link7 --fixes` exe's World.obj brings `__real@c7c35000` (the -100000.0f of the line of sight guard) and its
weather.obj has `rainFramesDue`; the ld `--fixes` exe links with AddRain 0x62b bytes (the original's 0x5d0). Without
`--fixes`, the ld non-matching exe is byte for byte main's and LINK's differs only in its link time stamps; `build.py`
still matches.

**Learned.** Defining NONMATCHING in every file (as the IDE's Normal does) doesn't work for ld's link: a matching file's
own NONMATCHING code drops rows' strings (osw.cpp's "Cannot find 800x600x32 video mode") and adds static functions no
row places (osw.cpp's `RestartForRenderer`...). So matching files get `GTA_FIXES` alone. A fix's new static in a function
renumbers the function's other statics' scopes (`?rainAlphaMult@?CO@` became `?CP@`): ld's `ready_object` now finds a
data row by name and function under `--fixes`, and keeps a fix's own static's section (no row) in the object. The
`--fixes` objects go to `build/*-fixes` folders, as `build/src` is where LINK and the SecuROM pass take the matching
build's objects from (an earlier try overwrote them).

**Next.** A fix that adds a function to a fully matching file would still not link with ld (only LINK's link takes it).
