# A declaration Android's own first draft makes in the same file is at home there, so date both sides with `git log -L` before tagging it

Family: tools

**Symptom:** a `.cpp` declares a global another unit defines (`extern bool gPlayerPedVisible;` in script4.cpp) and
carries `FAKEMATCH (#4061)` as a declaration outside its home, but moving it to the definer's header breaks a count
window. Five such externs were tagged: script.cpp:86 and script13.cpp:69 (`gAllowScriptedFixedCameraCollision`),
script4.cpp:73 and Init_overlay.cpp:156 (`gPlayerPedVisible`), savegame_overlay.cpp:71
(`gbCineyCamMessageDisplayed`), all defined in Camera.cpp.

**Try:** before calling any header a declaration's home, check where Android's text declares it, and whether that
text is Android's own. hdr (#4131) and aud60 (2026-11-25, its audit) found:

- Android declares each in the same file as ours: Android's script.cpp:105, script13.cpp:75, script4.cpp:67,
  Init_overlay.cpp:149 and savegame_overlay.cpp:195. No Android header declares `gPlayerPedVisible`,
  `gbCineyCamMessageDisplayed` or `gAllowScriptedFixedCameraCollision`. The only other mentions are Camera.cpp's
  definitions.
- `git -C ../gtasa-android log -L` on each gives one commit, a first draft of that file (#739, #471, #472, #577 and
  #748, 2026-10-25 to 10-30). `git log -L` on our lines gives later commits (2026-11-08 to 11-10). So Android's lines
  are older than ours, and no PC-forms wave can have copied them from us.

Then the declaration is at Android's place, and the home rule
([11-24-2045](2026-11-24-2045-a-declaration-scanner-row-is-home-in-androids-header-then-the-sdk-modules-then-the-definers-so-a-pc-only-name-in-its-definers-own-header-stays.md))
is met: Android's text has no header home for it. The ruling's keep-tagged clause is about inlines and macro variants,
and it lists a declaration order as readable. hdr turned the five tags into plain notes; aud45's #4074 had done the
same for Camera.cpp's CLAMP and VisibilityPlugins.cpp's SQR, which Android's first drafts write the same way.

Check the date on both sides every time: the same test that clears these would condemn a line Android took from us.
And the other way round, a header is not a home only because it is the definer's: Android declares
`gbBigWhiteDebugLightSwitchedOn` only in its user (Android's Camera.cpp:4250; ours is now in Globals.h), and three
Camera.cpp globals cmk2 put in Camera.h only in theirs (Android's script.cpp:104, World.cpp:68, Renderer.cpp:63). Both
placements are readable, so neither needs a tag.

For a macro, the same test needs two more conditions (l61, #4143): Android's macro has our body, or one that gives
PC's bytes; and the name doesn't redefine a home header's macro or inline that our file sees. stdkey.c's RtQuatNegate
fails the second: Android's first draft has it (Android's stdkey_hanim.cpp:8, d1758dd, #502), but PC sees the SDK's
rtquat.h one. BoneNode.cpp's DEGTORAD fails the first (Android's body is 218 bytes off). Both are written out instead,
which the ruling counts as plain: stdkey.c negates with rwplcore.h's `RwV3dNegate` and then the real part
(stdkey.c:53-54 and 98-99), in the SDK object's order, and BoneNode.cpp converts as `(euler->x * PI) / 180.0f`
(BoneNode.cpp:318-320), QuatToEuler's shape turned round. aud61 found libGTASA's stdkey_hanim.cpp:186 has the negate
at one column (9), a macro call in the original. A written-out expansion of it is still plain under the ruling.

**Issues:** #4061: these five sites are resolved (plain notes). #4061 stays open for its other sites.
