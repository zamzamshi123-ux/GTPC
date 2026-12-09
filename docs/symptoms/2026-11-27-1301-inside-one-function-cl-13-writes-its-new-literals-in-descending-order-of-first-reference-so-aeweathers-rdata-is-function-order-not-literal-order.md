# Inside one function cl 13 writes its new literals in descending order of first reference, so AEWeather's `.rdata` is function order, not literal order

Family: data

**Symptom:** an object's `__real@`/string COMDATs come out in another order than the original's though the function
that uses them is right. AEWeatherAudioEntity.obj's five private literals are 0.35636, 0.25 (a double), 0.0375,
1.75, 1/0.95 in ours, and 1.75, 1/0.95, 0.25, 0.0375, 0.35636 in the original (862e2c-862e48). rdl's census
(#3736 7214809565) read part of it as an order inside UpdateParameters ("the thunder branch's literals before the city
noise's", its class (f)), and
[11-27-0958](2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md)
has that reading.

**Try:** order a function's literals by aew's rule (2026-11-27, #3736 7218256296; logging cl 13 on the build's
`.pch`, zsrv's scratch `fm/aew/kit/lg.sh`): **inside one function, cl 13 writes the literals it's the first to use in
descending order of where its code first references them.** A literal another function already emitted stays with
that one. Over all 476 cl objects in build/src, 5,769 of 5,775 adjacent pairs of a function's own literal COMDATs are
in descending offset order (`fm/aew/kit/revcheck.py OBJ...`, `litusers.py OBJ [regex]`). The 6 exceptions are strings
and GUIDs that file-scope tables use too (VehicleModelInfo's rotor names, osw's CLSID_FilterGraph and
IID_IVideoWindow, AEWMADecoder, UserTracks/AEUserRadioTrackManager), which come out with the file-scope data.

AEWeather, offsets of each literal's first reference in its function:

| function (emitted) | literals, as written |
|-|-|
| AddAudioEvent (ours first) | 0.4 +0x183, 0.35636 +0x13b, 0.25 (double) +0xec, 0.0375 +0xd1 |
| UpdateParameters | 1/500 +0xb3e ... 1.75 +0x516 ... 1/0.95 +0x49f ... 0.05 +0x14b, 10.0 (double) +0x141 ... 0.25 +0xb3, 0.0375 +0x9d (these two only when it's emitted first) |

0.25 and 0.0375 are shared by AddAudioEvent and UpdateParameters' thunder branch, so whichever is emitted first takes
them. Ours emits AddAudioEvent first, though main's AEWeatherAudioEntity.cpp defines UpdateParameters (:244) ahead of
AddAudioEvent (:467): UpdateParameters is held (`??0CColPoint`, Placeable's GetRight/GetForward/GetPosition copies and
Magnitude, as hlb and f21 found). AddAudioEvent's descending run (0.35636, 0.25, 0.0375) then UpdateParameters' (1.75,
1/0.95) is ours exactly; UpdateParameters first (1.75, 1/0.95, 0.25, 0.0375) then AddAudioEvent's (0.35636) is the
original's exactly. A diagnostic hold on AddAudioEvent (`volatile float fDiag = vLeft65.Magnitude();`, scratch only,
never to land) gives the original's order on the real cl 13. So **class (f) doesn't exist**: UpdateParameters' text is
in order, and AEWeather's `.rdata` is class (a), AddAudioEvent's place in emission order, the original's own hold, with
no readable lever (f21's census).

**This corrects 11-27-0958's `.rdata` file in two places.** Its "the thunder branch's 0.25 and 0.0375 come before the
city noise's 1.75 and 1/0.95" was an ascending-order reading. And its switch lead ("the same bytes come out either
way") is wrong: Android's switch shape with PC's bodies gives 505a00 0xe58 bytes against 0xe00 (try-func DIFFERS), as
cl 13 makes a jump table (`dec eax; cmp eax, 4; ja; jmp [4*eax]`) where the original has `cmp eax, 1; jne 505bd0`, and
the literal order stays the same. PC's if chain stays. The rest of that file (reverse definition order by section,
literals with their function, AECollision's literal order as emission evidence) holds.

**Literal order as emission evidence** now reads in both directions: a function's run is descending, so a break in
descent between two runs marks where one function's literals end and the next one's begin. That's how AEWeather's
five split into AddAudioEvent's and UpdateParameters'.

**The AEWeather + EventHandler table** (aew, on main d9ebb717a, rdl's `rlink.py orig`: LINK 7's real link with only
the named objects' `.rdata` reordered to the original's; `.text` 0x3c4ad3 / 90.41% throughout):

| `.rdata` in the original's order | bytes in place | `.rdata` sections off |
|-|-|-|
| none (main) | 0x40ba8 (89.97%) | 1,507 |
| AEWeather alone | 0x361e9 (75.22%) | 4,457 |
| EventHandler alone | 0x1194c (24.44%) | 6,529 |
| both | 0x4778e (**99.34%**) | 107 |

AEWeather alone puts its five literals in order but takes away the -4 that cancels EventHandler's +8 today
([11-27-0958's cancelling offsets](2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md)),
so the band after it becomes +8. The two land only together, and both are function-order fixes: AddAudioEvent behind
UpdateParameters, and EventHandler's `CEventLeaderExitedCarAsDriver` constructor copy ahead of the five task
constructors (#3750).
