# Android's RWMBR RenderWare includes are mobile's source build, so they're no backed count payment for PC

Family: locals

**Symptom:** a count-fragile unit needs a payment, and its Android file includes headers ours doesn't. Some are
RenderWare's internal SDK headers: Android's Init_overlay.cpp:120-127 includes `bacamera.h`, `baframe.h`,
`baraster.h`, `plcore/bamatrix.h`, `texdb/batexdb.h`, `world/balight.h`, `world/baworld.h` and `world/baworobj.h`
from `../../RWMBR/SDK/`. Six of the eight have a copy in our `src/RenderWare` (`batexdb.h` and `baworld.h` don't).
pay13 (#3812) included those six in Init_overlay.cpp (now its :126-131): +94 symbols in Init_overlay's own stream and
nowhere else, +99 at LoadHandlingData's (5bd830) keys with the rest of the change, +35 mod 64. That paid for glass.h's
and VehicleAnimGroupData.h's DWARF locals
([11-22-1124](2026-11-22-1124-a-local-in-a-header-inline-costs-one-count-symbol-in-every-unit-that-reads-the-header-called-or-not.md))
and Frontend.h's four members
([11-20-1317](2026-11-20-1317-under-the-real-precompiled-header-camera-cpp-is-the-binding-count-fragile-unit-and-a-header-move-it-reads-costs-about-57.md)),
and moved Init_overlay's room from -31..+0 to -19..+29.

**Try:** don't count an RWMBR internal include as backed for PC. PC's SDK (`deps/rw36/RW36/Graphics/rwsdk/include/d3d9`)
ships only the generated public headers. Each internal header is a section of one of them, marked `Automatically
derived from: C:/daily/rwsdk/src/...`: `bacamera.h`, `baframe.h` and `baraster.h` in rwcore.h (:4448, :3876, :1194),
`plcore/bamatrix.h` in rwplcore.h (:3754), and `world/balight.h` and `world/baworobj.h` in rpworld.h (:2105,
:4172). PC's game code links the SDK's prebuilt objects, and no other PC game file includes them. RWMBR is mobile's
build of RenderWare from source, and our `src/RenderWare` headers are our reconstruction for the RenderWare code we
compile, so the 94 symbols are our text's: an invented pad (aud23, #3816, and its comment on #3812). It needs a
FAKEMATCH tag, kept small and last
(pads are allowed only tagged), or a backed payment in its place. On 65ee6d95f Init_overlay.cpp:123-131 (at fe4814f6f) still has
pay13's untagged note, left to blk2 (#3403). pay13's rule stands for game headers: an include that a fragile unit's
Android file has and ours lacks can pay a lot in one unit, and Android's include lists have paid before
([11-21-1111](2026-11-21-1111-an-include-added-to-the-header-a-unit-reads-first-pulls-whole-later-headers-ahead-of-its-key-so-androids-includes-can-pay-in-either-direction.md)).
Init_overlay's other Android-only includes (MobileMenu, TouchInterface, WidgetListShop) are mobile's and don't pay.

**How the 94 were paid back (blk2, #3822, and aud24, #3826).** One unbacked payment can be replaced by several small
ones from different streams, as long as the unit's net lands in its window. blk2 removed the six includes (-94) and
added cheat.h's three DWARF-only declarations (+5, shared with Stats and carctrl, which keep;
[11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md))
and Android's forward declarations of five of Init_overlay.cpp's own functions (its :159-163, +6). The net is -83, or
-19 mod 64, exactly the bottom of pay13's -19..+29, and Init_overlay's room became 0..+48 with none downward. Without
either part (-89 or -88) LoadHandlingData breaks. The cheat.h declarations are backed, but aud24 found the forward
declarations aren't: a free function's forward declaration leaves nothing in libGTASA
([11-22-1800](2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md)).
They're tagged `FAKEMATCH (#3824)` (Init_overlay.cpp:171-182 (at 6621b8cec)), a pad of 6 in place of one of 94.
