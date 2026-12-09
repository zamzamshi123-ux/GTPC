# A cost on the gap between two count keys can't be paid by a header declaration, which moves every key alike, so the payment has to be real symbols between them

Family: tools

**Symptom:** a backed move inside a .cpp takes symbols from some of a file's count keys and not others, and the
fragile functions that read two of them together flip. A declaration added to a header the unit reads doesn't help,
however many symbols it has. cam2 met it in Camera.cpp (#3750
[7240486293](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240486293)). The original has the
implicit constructors `??0CCam`, `??0CHandShaker` and `??0CIdleCam` (517730, 517740, 517760) right after
CCam::Process_SpecialFixedForSyphon (517500). Moving Process_SpecialFixedForSyphon to libGTASA's place (Camera.cpp:19261,
after IsTimeToExitThisDWCineyCamMode, IsTargetInWater and DoAverageOnVector) puts it after CCamera::AvoidTheGeometry,
which it calls. It then comes out at the second pass's end, with the three constructors after it, and Camera.obj's
copies out of place go 13 → 7 (only the precompiled ones left). But the move costs -21 on `gHCM`,
`persistantLampPostPosBirdy` and `"BUSTED"` and 0 on `gHandShaker`, TheCamera and TheText. Process_DW_HeliChaseCam
(51a740) and Process_DW_BirdyCam (51b850) then differ. Both read `gHCM` or Birdy against `gHandShaker`
([11-14-2140](2026-11-14-2140-camera-cpps-three-windows-mapped-jointly-arrestcamone-on-thetext-and-busted-helichasecam-on-ghcm-and-ghandshaker.md)),
and no top-of-file shift fixes it: cwprobe `--only Camera` on the trial differs at every shift 0..63, as
Process_DW_CamManCam (51b120) fails at exactly the shifts (32..52) where 51a740 and 51b850 would both pass.

**Try:** price the gap, not the total. cam2 swept trial-only `extern int` pads ahead of `gHCM`, after `gHandShaker`
(`fm/cam2/kit/padsweep.sh`, serial try-func):

| pads p between gHandShaker and gHCM | 51a740 | 51b850 |
|-|-|-|
| 8..10 | matches | differs |
| **15..27** | matches | matches |
| 28..45 | differs | matches |
| any other | differs | differs |

So the move needs +15..+27 (mod 64) real symbols between `gHandShaker` and `gHCM`, a net -6..+6 against its -21, which
is Camera's room. A declaration in a header shifts every key alike, the gap included, so it can't pay this. That's the
two-key case of [11-24-1405](2026-11-24-1405-two-fragile-functions-whose-keys-move-together-can-want-disjoint-windows-so-write-each-window-as-a-range-of-one-keys-number-and-solve-for-the-payment.md),
and the [payment next to the move](2026-11-23-0600-a-precompiled-header-payment-has-to-sit-next-to-the-move-not-just-total-64.md)
rule inside one file. Look for real symbols the original's file had in that span, and stop when there are none. cam2
found none:

- **File-scope declarations:** every variable of libGTASA's Camera.cpp CU is in ours except `currentPad` (mobile: a
  CPad::GetPad dynamic initialiser) and `CamModeToRestore` (an int with storage but no location in the DWARF, which would
  add `.bss`). Android's file-scope declarations are all in ours but `currentPad`.
- **DWARF locals missing ahead of `gHCM`:** at most about 5, and each is mobile-only (`fBarHeight` in the widescreen
  code, the RenderQueue macro's `send`, `bUsingMouseOrTouch`/`vecTouch`), would steer code (`is2ndPlayer`/`vec`), or is
  a known difference (`ForwardResult`).
- **DWARF-order moves of later functions whose libGTASA place is ahead of `gHCM`:** CIdleCam::Run at libGTASA's :2858
  gives +9, but Run is then held a pass longer and takes CIdleCam::Process, Process_FollowPed_SA, Process_Cam_TwoPlayer
  and CCam::Process with it (own 13 → 18). Run with Process_Fixed (:5548) and TryToStartNewCamMode (:15331) gives +400
  (16 mod 64) and keeps all four functions, but own goes to 18 and `.data` falls. The DW block alone moves only Birdy
  (-32) and then needs 8..10 pads, which nothing real ahead of `gHCM` gives.

So the three constructors are count-blocked under the current rule (no tagged pads, no include-order payments), and
the price is exact: +15..+27 symbols between `gHandShaker` and `gHCM`. Write such a block's price as the span it needs
and the range, so a later backed find can be checked against it without a sweep.
