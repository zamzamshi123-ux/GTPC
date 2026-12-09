# 2026-11-13: a fifth FAKEMATCH pass with the logging compiler (fmx)

**Done.** Went through the open `cleanup` issues with no comment in the last six hours. I skipped Camera.cpp, #1157,
#2317's files and the count-fragile pads, and took the ones whose workaround is local to one function. Two tags go.
Three more look like the original's form, so their issues have the log evidence and a question for the maintainer.
Two were released. Each issue has a comment with what was measured.

| Tag | Function | What it came to |
|---|---|---|
| #2268 | `CHud::DrawSubtitles` (58c250) | Android's hud.cpp has no `HUD_X`/`HUD_Y` at all and writes every screen scale as `k * (RsGlobal.screenWidth / 640.0f)` (`MessageWidth`'s line in this same function). So the widescreen `SetScale` written that way is Android's spelling, and only our macro has the outer brackets. Tag removed. |
| #2018 | `CPools::CheckPoolsEmpty` (551950) | The bare `GetNoOfUsedSpaces()` calls now go into a local nothing reads, the `int32 spaces = ...` idiom of ShutDown (both Android's and ours). Same object, whole file matches. Tag removed. |
| #2269 | `CWeapon::FireSniper` (73aac0) | Logged: with the test, `_bFiredByPlayer$` gets an allocator node (ebx) and the arms are joined by `merge hoisted n=9` after allocation. With Android's lone `*= 16.0f` the log never names the flag. So the original had a test with equal arms (#2231's rule). Asked to close. |
| #2165 | `CVehicle::DoHeadLightBeam` (6e0e20) | Every expression form of the alpha (Android's `?:`, bracketed, or as the local's initialiser) is 319 bytes. Only a value set to `col` and overwritten by an `if` (or the vertices written out) gives one `col << 24` for the unrolled loop. Asked to close. |
| #2238 | `CVehicleModelInfo::CreateInstance` (4c9680) | Android's structure (two `RpClumpGetFrame`) is 212-216 bytes. Its copies take ecx and edx, so the next scratch load gets eax where the original has edx. The original therefore generated one `RpClumpGetFrame`: the tagged shape. Asked to close. |
| #1640 | `CAutomobile::ProcessSwingingDoor` (6a9d70) | Android's `{0, 0, 0}` plus 2-7 initialised dummies match (1 and 8 don't), so the original has 2-7 more numbered symbols. None of Android's own spellings (local static, `Door[DoorID]`, outer `orien`) supplies them, and Android's condition is other code. Released. |
| #2302 | `CAEVehicleAudioEntity::ProcessAIHeli` (4fee20) | Android's clamp `MAX(MIN(x, 1), 0)` is other code (11 bytes longer). Nothing else in Android's text differs ahead of the region break. Released. |

**Learned.** The scratch-register turn (missed-techniques S2) can count how many copies of a statement the original
GENERATED before cross-jumping. When two copies would take two turns and the original's next scratch load is only one
turn on, the source had one copy, not two that merged (#2238). Our `HUD_X`/`HUD_Y` macros are this repository's
invention: Android's hud.cpp spells the scale out with no outer brackets. So for hud.cpp's bracket and scheduler-node
tags, Android's spelling is the natural form to test first.

**Next.** #1640 needs 2-7 named symbols ahead of line 2636 with a natural source. #2302 needs six forwarded-copy nodes
ahead of `xy_normalised`.
