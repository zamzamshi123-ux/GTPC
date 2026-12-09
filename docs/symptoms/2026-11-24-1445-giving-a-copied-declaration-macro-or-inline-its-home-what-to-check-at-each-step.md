# Giving a copied declaration, macro or inline its home: what to check at each step

Family: tools

**Symptom:** under the 2026-11-24 rulings ([CONTRIBUTING.md](../../CONTRIBUTING.md): "inlines outside their own .h
are most likely wrong and will impact counts in the normal build"), a .c/.cpp holds a copy of something that has a
home elsewhere: a prototype or typed `extern`, a class stand-in, a macro copied from a project or SDK header, or an
inline body. Our mac, aud45, c51, aud46, sti, aud47, hom, osw and xpr passes (#4071 to #4086) moved a few hundred
of them home with the same bytes. Some stayed, tagged `FAKEMATCH (#4061)`.

**Try:** take each copy through these checks, in order. Each links to the file with the cases.

1. **Is it a copy at all?** A macro with a name of its own that libGTASA's DWARF never inlines as the header's inline
   in this file is the file's own
   ([11-24-1405](2026-11-24-1405-a-files-own-macro-isnt-a-copy-of-a-header-inline-that-libgtasa-inlines-nowhere-in-the-file-so-count-the-inlines-users-before-tagging-it.md)).
   An overload the header lacks isn't a copy either (sti's TaskAnims.cpp `RpAnimBlendClumpGetAssociation`, which xpr
   gave a home in RpAnimBlend.h).
2. **Can the home be included?** The SDK's `rpdbgerr.h` needs a one-line rpplugin.h in the folder
   ([11-24-1405](2026-11-24-1405-the-sdks-rpdbgerr-h-can-be-included-with-a-one-line-rpplugin-h-in-the-including-files-folder-so-a-renderware-files-own-rwerror-copy-goes-home.md)).
   The DirectX SDK goes in by relative path, ahead of `<initguid.h>` and of rwcore.h
   ([11-24-1405](2026-11-24-1405-the-directx-9-sdks-d3d9-h-goes-in-by-relative-path-and-replaces-copied-d3d-defines-and-vtable-stand-ins-ahead-of-initguid-h-and-of-rwcore-h.md)).
   A home that must stay free of `<windows.h>` can use `long` for HRESULT and structs by their tag
   ([11-24-1405](2026-11-24-1405-a-header-that-must-stay-free-of-windows-h-can-still-declare-directx-typed-functions-with-long-for-hresult-and-structs-by-their-tag.md)).
   A unit with no header gets a new one: xpr added eleven (Core/Main.h, RwStuff/RwCam.h, Renderer/StencilShadows.h,
   ...).
3. **Does the copy's signature match the definition's?** If the difference is invisible, the home takes the
   definition's and the callers follow, maybe with a local retyped
   ([11-24-1405](2026-11-24-1405-a-declaration-copys-signature-can-disagree-with-its-definition-unseen-so-the-home-takes-the-definitions-and-a-callers-local-may-need-its-type.md)).
   If the call's bytes need the copy's, it stays tagged
   ([11-24-1405](2026-11-24-1405-a-stand-in-can-carry-a-signature-the-bytes-need-that-its-home-lacks-so-compare-the-calls-pushes-and-this-with-the-homes-declaration-before-replacing-it.md)).
4. **Does the home macro give the same bytes?** Brackets decide how far cl 13 folds a constant chain
   ([11-24-1405](2026-11-24-1405-brackets-in-a-macro-body-stop-cl-13-folding-its-constant-into-a-later-multiply-so-a-bracket-variant-of-a-home-macro-can-be-what-the-bytes-need.md)).
5. **What does it cost a fragile unit?** A home read by a count-fragile unit moves its keys. Price it with crX's
   `cwprobe.py`, and when two functions' windows conflict, solve for a payment between their keys
   ([11-24-1405](2026-11-24-1405-two-fragile-functions-whose-keys-move-together-can-want-disjoint-windows-so-write-each-window-as-a-range-of-one-keys-number-and-solve-for-the-payment.md)).
   Backed payments: an unbacked prototype removed
   ([11-22-1800](2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md)),
   a DWARF local, used if its DIE has a location
   ([11-24-1405](2026-11-24-1405-read-a-dwarf-locals-location-before-calling-it-unused-one-with-a-range-is-used-and-the-rows-give-its-uses.md)),
   and an include moved where only one unit's order changes. On main after #4086, Camera.cpp has no upward room, so
   any new symbol in a header it reads (Camera.h, Entity.h, Vehicle.h, Pad.h, ...) needs a payment first.
6. **Is the include order still needed?** Once a body is out of its class, the declaring headers' order no longer
   orders its copies
   ([11-24-1405](2026-11-24-1405-once-an-inlines-body-is-defined-out-of-class-in-the-cpp-the-order-of-the-headers-that-declare-it-no-longer-orders-its-copies.md)).
   An include put where the stand-in was keeps the unit's declaration order (hom: Init_overlay and gangwars kept).
7. **Before trusting a copy's comment**, grep the home: CustomCarEnvMapPipeline.cpp's two `RwD3D9*Light` copies said
   "not in the SDK's headers", and both were in rwcore.h.

Leave the old copies' alias rows in config/aliases. Every pass above left them, as they're unused once the callers
use the matched names. xpr's scanner (`~/.cache/gtasa-pc/fm/xpr/scan.py`) lists what's left: 82 game-unit rows after
#4086, 50 of them next to a `#4061` tag and 32 RenderWare driver internals whose src/RenderWare homes lack them.
After dcl3 (#4099) it lists 60, and each is home, tagged or a misread. Which header counts as a row's home, and why
most header rows stay, is in
[11-24-2045 (homes)](2026-11-24-2045-a-declaration-scanner-row-is-home-in-androids-header-then-the-sdk-modules-then-the-definers-so-a-pc-only-name-in-its-definers-own-header-stays.md).
