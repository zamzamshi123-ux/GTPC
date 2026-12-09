# 2026-11-16: Camera.cpp's sixteen nullsubs, written as free functions (dec1)

**The never-attempted list** (main at 3da417f4e): 91 functions of Game/ and RenderWare/ in config/functions.csv have no
row in config/matched/, all of them game code (RenderWare has none left without a row). None has a draft. All but four
(4633d0, 4d8380, 4d8390 and 5eccb0's funclet 83db40) are named in earlier journals, but as listed or identified and
left, never written: 48 bare `ret` / `ret N` stubs, 11 constant returns (`xor eax, eax`, `fld` of a constant or of
the argument, `mov eax, ecx`), 16 thiscall getters, setters and 5b2ab0's constructor shape, of classes in shared
headers, MemoryMgr.cpp's 72f380 (`CreateSemaphoreA`), 3 WM_KEY lParam helpers in osw.cpp, hud.cpp's 588800,
fxEmitter.cpp's SinTabel/CosTabel pair, the 7 static initialisers, and `std::vector`'s 5eccb0 with its funclet.

**Done here:** Camera.cpp's 50e290-50e330 (eleven) and 50e390-50e3d0 (five), in #2887's form: free functions with
their placeholder names at the end of Camera.cpp, `__stdcall` with `int` parameters for the `ret N` ones, tagged
FAKEMATCH #2909. At the end of the file they add no symbol ahead of Camera.cpp's four pinned ones.

**Identity, checked:** Camera.h declares, from the DWARF (Camera.h:318-335), CCam members that neither our Camera.cpp
nor Android's defines (Android has only an empty Process_BehindCar), whose argument counts fit some of the pops:
Process_BehindCar, Process_Circle, Process_Debug, Process_ModelView, Process_TopDown and Process_TopDownPed take four
(`ret 10h`), ProcessBetaForCar three (`ret 0Ch`), SaveRoutine, LoadRoutine and WorkOutCamHeightWeeCar two (`ret 8`),
ClipAlpha and ResetFirstPersonUpCastFixer none. That's six for fourteen `ret 10h` stubs and nothing for the `ret 4`,
nothing in the exe refers to any of the sixteen, and Android's file has only Process_SpecialFixedForSyphon (defined on
PC at its own address) and Process_BehindCar between DoAverageOnVector and ShouldPedControlsBeRelative, where PC has
five stubs. So none is assigned; #2909 lists the candidates. Defining them as those members would need no header
change, so whoever finds an order can move them.

**Next:** the other files' stubs (separate PRs), then the getters, which need members in shared headers.
