# Reordering declarations within a header, count unchanged, moved no count-fragile function under the real precompiled header

Family: locals

**Symptom:** libGTASA's DWARF declares a header's members or enum in another order than ours (a declaration line
before its neighbour's), and the header is read by count-fragile units. Moving it looks risky, because adding a symbol
there costs a payment
([Camera binds](2026-11-20-1317-under-the-real-precompiled-header-camera-cpp-is-the-binding-count-fragile-unit-and-a-header-move-it-reads-costs-about-57.md)).

**Try:** move it, and check the eleven units. afx (#3582) moved three, under the real precompiled header (#3573), and
the full build matched, `try-func --all` had 0 failed, and all eleven fragile units (carctrl, Camera, EventHandler,
PedGroup, train, AEPedSpeech, AEPoliceScanner, shopping, ControllerConfig, Init_overlay, Stats) had 0 failed, with no
window spent:

- TaskCar.h: `CTaskComplexDriveToPoint::HasAchievedTarget` above `SetTarget` (DWARF 1708 < 1710);
- TaskSecondary.h: `CTaskSimpleDuck::GetMoveFwdDirection` after `ForceStopMove` (585/586/587);
- AESoundManager.h: the anonymous `AE_SOUND_*` enum ahead of `class CAESound` (DWARF 50 < 86), across the whole class
  and its in-class bodies:

```diff
 #define SOUND_FORCED_FRONT 0x1000
 
+enum
+{
+    AE_SOUND_NOT_PLAYING,
+    AE_SOUND_VIRTUALLY_PLAYING,
+    AE_SOUND_PHYSICALLY_PLAYING,
+};
+
 class CAESound
 {
 ...
-enum
-{
-    AE_SOUND_NOT_PLAYING,
-    ...
-};
-
 #define MAX_VIRTUAL_SOUNDS 300
```

So within a header, what the fragile functions see is how many symbols come before them, not their order. Three moves
is a small sample, and none of them crossed a header boundary. afx left Renderer.h's `RenderOneFadingObject`/`GetFadeDistance` alone, as Renderer.h
is in the precompiled header and pchplace (#3382) holds it.
