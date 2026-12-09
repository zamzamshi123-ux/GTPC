# 2026-12-02: x86-64 and Vulkan on the real GPU, side by side; a pad's stick held down and UV animation on 64-bit (lx44, #4719)

After rv6's #4727 (the backend on RADV, the aarch64 cross link). Port code, linux-port.yml, docs, and one `GTA_PORT`
form in `src/RenderWare/plugin/uvanim`: the matching builds are unchanged. MoltenVK is skipped: macOS is on hold, and
Metal is the plan there (#4680).

**Set-up.** The scene hook (`port/linux/tools/scene-hook.patch`) in a scratch worktree, built four ways from the nix
shell (i386 and `--arg x64 true`, each with `-DGTASA_PORT_VULKAN=on`). Every run in bwrap with `--unshare-net`, its
own `/dev` with only `/dev/dri` bound, a tmpfs `/run/udev`, SDL's offscreen driver, `ALSOFT_DRIVERS=null`: GL on
radeonsi, Vulkan on RADV (the shell's `radeon_icd.<arch>.json`), an AMD RX 5700 XT, Mesa 26.3. `side-by-side.py`'s
`run_linux`, wrapped to add `/dev/dri` and the offscreen driver, for all 28 scenes (the fx-* and underwater ones
included), the back buffer through the test pad's `screenshot`. Wine's D3D9 frames: the hooked link7 exe of lx43's run
(the hook's `src/` part is the same as main's), 13 scenes re-run here, the fx-*, underwater, grove-noon/rain/hud and
shadow-noon ones from lx43's runs of last night.

**Found: on x86-64, CJ ran off on his own.** In the first x86-64 runs every scene's player was 20-35 m from where the
hook put him (the restaurant's fell through the floor to z 888), the movies were skipped at once (i386 plays them to
their end), and in free play CJ ran with no key held. A trace of the pad: `CPad::NewState`'s left stick was 2097, 2097
with nothing pressed. That is 32768 x 0.0005 x 128: `CapturePad`'s scaling of the middle of DirectInput's default
range, 0 to 65535, so `diPadSetRanges`' -2000 to 2000 never took. The disassembly of `PadDevice::SetProperty` in the
x86-64 build is `return E_NOTIMPL` and nothing else: the stand-in `dinput.h` spelled `DIPROP_RANGE` as DirectInput
does, `MAKEDIPROP(4)`, `*(const GUID *)4`, and the device tested `&property != &DIPROP_RANGE`. A reference bound to
address 4 is undefined behaviour, and clang (x86-64 and aarch64, not i386) folded the test to true. CI's aarch64
build of main has the same one-instruction `SetProperty`. Any pad attached does it, the tests' virtual pad and a
player's real one alike; with no pad the game wasn't touched.

- **Fix:** the property ids are real `GUID` objects (`PortDIPropRange`, `PortDIPropDeadZone`, `PortDIPropVidPid` in
  `dinput_port.cpp`), still compared by address. `GetProperty`'s `DIPROP_VIDPID` had the same test.
- `guiddef.h`'s `GUID` was 24 bytes under LP64 (`Data1` an `unsigned long`); 16 now, as on every Windows ABI, with a
  `static_assert`. Nothing read a GUID from a file, so this one was latent.
- After the fix: every x86-64 scene's player is where the hook puts him (2475.0 -1668.0 13.3 in grove-noon, as i386),
  the movies play to the end, and the aarch64 build (under qemu-user) keeps its player in place too.

**Side by side** (|A-B| over the whole frame / PSNR; W = wine's D3D9, the hooked Windows exe):

| scene | W / i386 GL | W / i386 VK | i386 GL / i386 VK | i386 GL / x64 GL | i386 VK / x64 VK | W / x64 VK |
|---|---|---|---|---|---|---|
| grove-noon | 3.5 / 28.4 | 3.1 / 28.5 | 5.0 / 26.1 | 0.4 / 36.9 | 0.2 / 38.8 | 3.2 / 28.4 |
| grove-evening | 3.1 / 29.6 | 3.0 / 29.1 | 4.5 / 26.9 | 0.4 / 36.3 | 0.2 / 39.0 | 2.9 / 29.2 |
| grove-night | 1.5 / 32.8 | 1.7 / 30.9 | 2.1 / 30.3 | 0.1 / 44.3 | 0.1 / 41.8 | 1.7 / 31.1 |
| grove-fog | 3.4 / 30.1 | 2.4 / 30.8 | 4.3 / 28.0 | 0.1 / 41.8 | 0.3 / 46.6 | 2.6 / 30.9 |
| car-close | 3.4 / 31.0 | 2.6 / 31.8 | 4.6 / 28.5 | 0.4 / 36.3 | 0.8 / 31.8 | 3.0 / 29.5 |
| skyline | 1.4 / 34.0 | 1.5 / 34.2 | 1.6 / 32.3 | 0.9 / 33.5 | 0.5 / 37.4 | 1.6 / 33.4 |
| shadow-morning | 3.3 / 31.2 | 2.6 / 32.9 | 4.9 / 28.8 | 0.1 / 38.3 | 0.0 / 54.1 | 2.6 / 32.9 |
| shadow-noon | 3.4 / 31.5 | 2.8 / 32.5 | 5.1 / 28.7 | 0.3 / 38.3 | 0.4 / 35.4 | 2.8 / 31.7 |
| shadow-evening | 3.5 / 30.2 | 2.7 / 32.1 | 5.0 / 28.5 | 0.1 / 42.0 | 0.1 / 39.2 | 2.8 / 31.5 |
| menu | 0.0 / 61.6 | 0.1 / 52.0 | 0.1 / 52.2 | 0.0 / 99.0 | 0.0 / 99.0 | 0.1 / 52.0 |
| grove-hud | 5.6 / 23.0 | 5.4 / 23.1 | 5.0 / 26.0 | 0.4 / 35.8 | 0.5 / 39.6 | 5.2 / 23.1 |
| copcar-envmap | 3.4 / 28.7 | 2.3 / 30.6 | 3.9 / 28.4 | 1.5 / 29.2 | 0.5 / 33.8 | 2.5 / 29.5 |
| casino-envmap | 0.6 / 46.3 | 0.5 / 45.7 | 0.5 / 44.4 | 0.4 / 49.2 | 0.4 / 49.1 | 0.6 / 45.2 |
| flamingo-envmap | 1.3 / 37.2 | 1.9 / 33.7 | 1.9 / 32.6 | 0.0 / 65.6 | 0.0 / 80.2 | 1.9 / 33.7 |
| restaurant-dual | 1.4 / 28.9 | 1.5 / 28.1 | 2.2 / 26.6 | 0.4 / 37.6 | 0.1 / 55.6 | 1.5 / 28.1 |
| fourdragons-env | 0.5 / 44.6 | 0.5 / 43.1 | 0.4 / 43.4 | 1.2 / 25.4 | 0.0 / 99.0 | 0.5 / 43.1 |
| underwater | 3.9 / 32.9 | 3.8 / 33.0 | 0.6 / 45.4 | 0.5 / 46.7 | 1.8 / 38.0 | 4.1 / 32.4 |
| grove-rain | 10.3 / 25.3 | 20.3 / 20.8 | 22.6 / 19.8 | 8.7 / 25.9 | 19.2 / 21.4 | 8.9 / 26.1 |
| fx-night | 9.3 / 25.9 | 8.8 / 26.1 | 9.8 / 25.2 | 7.7 / 27.4 | 7.6 / 27.5 | 9.4 / 25.9 |
| fx-infrared | 9.7 / 24.8 | 9.7 / 24.8 | 10.6 / 24.1 | 8.6 / 26.1 | 8.8 / 26.0 | 10.0 / 24.7 |
| fx-heathaze | 4.0 / 27.8 | 3.6 / 27.9 | 4.9 / 26.4 | 1.5 / 33.5 | 1.4 / 34.8 | 3.6 / 28.1 |
| fx-speed | 2.4 / 34.2 | 2.4 / 34.0 | 2.7 / 32.2 | 0.2 / 42.4 | 0.2 / 44.8 | 2.3 / 34.2 |
| fx-darkness | 1.2 / 37.7 | 1.1 / 37.5 | 1.7 / 35.3 | 0.2 / 45.7 | 0.2 / 46.7 | 1.1 / 37.9 |
| fx-grain | 9.8 / 24.9 | 9.7 / 24.9 | 10.9 / 23.8 | 8.6 / 26.3 | 9.0 / 26.2 | 10.1 / 24.8 |
| fx-water | 4.9 / 26.3 | 5.8 / 24.7 | 3.7 / 28.3 | 5.6 / 25.1 | 1.1 / 37.3 | 6.1 / 24.4 |
| fx-radiosity | 3.6 / 28.4 | 3.3 / 28.2 | 5.0 / 26.0 | 0.4 / 36.2 | 0.3 / 37.9 | 3.3 / 28.5 |
| fx-cctv | 1.8 / 31.3 | 1.6 / 31.5 | 2.5 / 28.8 | 0.4 / 38.2 | 0.3 / 39.8 | 1.6 / 31.6 |
| fx-fog | 3.6 / 29.1 | 3.4 / 28.9 | 4.7 / 26.6 | 0.8 / 37.0 | 0.4 / 38.0 | 3.4 / 29.0 |

- i386 against x86-64 on the same renderer: 0.0-1.5 after both fixes, the noise of two runs (peds, the alpha-tested
  fences' dots, the neon's blink phase in fourdragons-env on GL, the water's ripple in fx-water). The random ones:
  the grain (fx-night, fx-infrared, fx-grain), grove-rain's streaks, and its lightning: a first x86-64 pass caught a
  flash in both renderers (|A-B| 93, the whole frame white; `CWeather`'s 200-in-65536 burst a frame) and a re-run
  didn't, so the row above is the re-run.
- GL against Vulkan: as rv6 found (fence dots, peds), 2-5 in daylight.
- Against D3D9: Vulkan is no further from wine than GL in any scene but grove-rain's random rain.
- 2 of the 56 i386 Vulkan scene runs (restaurant-dual, fx-speed) made no frame on their first try and did on the
  second (under a load of about 30 on 24 cores, five games at once); six more runs of each made their frames. The
  first tries' logs were overwritten, so whether those were the loading-screen stall of docs/symptoms is not known.

**Found: UV animation's parametric frames, x86-64 only.** After the pad fix, fourdragons-env still differed: the Four
Dragons' neon signs (`sign_neondollar&star`, the lights' `ab_optilite`) were dark and still on x86-64, in both
renderers, over 8 frames 1.5 s apart (i386's blink). A trace of `MaterialUpdateUVAnimCB` gave the same key frames as
read on both, but other matrices out of `RpMaterialUVAnimApplyUpdate`: i386 (1, 0, 0, 1 | -0.5, 0), x86-64 (0, 1, 0,
1 | 0, -0.5). `RpUVAnimParamKeyFrameApply` and the SDK's `RpUVAnimParamKeyFrameToMatrixMacro` read the
*interpolated* frame through `RpUVAnimKeyFrame`: its data is at 8 in both with 4-byte pointers, but at 12 in the key
frame and 16 in the interpolated frame with 8-byte ones, so every field came one float early (s0 read theta, the
translation the skew). Under `GTA_PORT` both read `RpUVAnimInterpFrame`'s own data (the macro, an SDK header's, is
given the address that puts its data there); the matching builds keep the original text in `#else` (gates below).
After it, the signs blink on x86-64 as on i386 (row above: Vulkan 0.0 / 99).

**Free play**, a new game from the menu, a scratch hook driving it (never committed): the intro's cutscene played to
its end; 300 frames after it the camera weapon's photo (`CWeapon::ms_bTakePhoto`, #4777's path) and a Sultan
(`VehicleCheat`, `SetPedInCarDirect`); 100 s of driving on the test pad's keys (W held, A or D tapped); the mission
ended and a save in slot 0; then out of the car and a walk. Five runs: x86-64 Vulkan (twice), x86-64 GL, i386 GL,
i386 Vulkan, all at PC's 25 fps limiter, no crash, no error. Each wrote `Gallery/gallery1.jpg` (800x600 JFIF) and a
202,752-byte save. The driving takes another road in each run (the keys aren't frame-locked): three crashed at the same
pole at 06:56 and were wasted (two x86-64, one i386, the same frames), x86-64 GL crashed elsewhere, i386 GL drove on.
Each save loaded in both builds (the hook's `GTASA_LOAD_SLOT`): x86-64's in i386 and x86-64, i386's in both, each
with the position, clock, day and money as saved (`loaded player 1785.98 -1625.76 13.50 area 0 clock 2:52 day 3` and
`1896.48 -1546.28 12.78` alike in both builds), and drove on. The hook's load leaves the menu flag set
(`m_field5c`), so its frames are black in every build, i386 too; through the real menu instead (Start Game, Load
Game, the slot, on the test pad's keys), the x86-64 Vulkan build loaded the i386 save into Idlewood at 02:50 and CJ
ran off as asked. The two saves have the same size and blocks; their bytes differ as two runs of one build do (2052
against 1300).

**aarch64**: the CI cross build links (#4765), and this one too with the hook. qemu-aarch64 (11.1, already on this
machine) runs it on aarch64 Mesa's llvmpipe and lavapipe; RADV isn't reachable through qemu-user (no amdgpu ioctls:
"no Vulkan 1.3 device with push descriptors"). grove-noon and underwater, GL and Vulkan, with this branch's fixes:
the player in place (the pad fix holds there: CI's aarch64 build of main had the same folded `SetProperty`), against
i386 on the RX 5700 XT
grove-noon 3.8 (GL) / 3.7 (Vulkan), underwater 5.0 / 4.3 (the ripple's phase, CJ's stroke, a random school of fish),
aarch64 GL against aarch64 Vulkan 0.7.

**CI** (`linux-port.yml`): a `build (x86-64, Ubuntu's packages)` job from a clean `ubuntu:24.04` (the amd64 `-dev`
packages, no multilib), and both Ubuntu builds with the Vulkan backend (`libvulkan-dev libshaderc-dev
mesa-vulkan-drivers`, `:i386` for i386: Ubuntu has shaderc's i386 library). Their Vulkan check runs on Ubuntu's
lavapipe (`lvp_icd.json`, no architecture in its name) on an Xvfb with SDL's X11 driver, since SDL 2.30's offscreen
driver has no Vulkan. All six jobs pass (run 46784712318).

**Gates** on the final tree: `build.py` ends in `matches`; `gta_sa.exe` and `gta_sa_original.exe` are
23343eaae1b8ec10; `gta_sa_normal.exe` equals `config/gta_sa_normal.sha256`; `try-func --all` 0 failed; the
non-matching build `built`; `check-relocation.py` only the usual unmoved values; `link7 --check`, `gen-ide --check`
and `count-windows --shifts -2:2 --check` pass.

**Left:** NVIDIA and Intel GPUs on Linux (none here); MoltenVK / Metal (#4680); the aarch64 build on a real arm64
GPU; the scene hook's `GTASA_LOAD_SLOT` leaving the menu on (a tool's, not the game's).
