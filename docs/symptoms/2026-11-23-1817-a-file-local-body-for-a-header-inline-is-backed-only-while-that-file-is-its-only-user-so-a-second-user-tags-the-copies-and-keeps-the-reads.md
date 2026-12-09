# A file-local body for a header inline is backed only while that file is its only user, so a second user tags the copies and keeps the reads

Family: calls

**Symptom:** a class's header declares an inline with no body, as Android's does, and one .cpp of another class
defines the body for itself, with a note that it is the only user. A later change finds the inline in a second file
(by libGTASA's columns, say) and gives that file its own copy of the body too.

**Try:** keep the second file's calls, and tag both copies FAKEMATCH, rather than going back to the member reads.
Camera.h declares `CCamera::GetViewMatrix()` with no body, as Android's does, and libGTASA has no out-of-line copy.
#3259 put the body in Sprite.cpp because Sprite.cpp was its only user, and Sprite.cpp has a copy of its own at 70cdd0
(gone since #4054). acc (#3950) then found the getter in occlusion.cpp. libGTASA's rows 68 and 93 (:11, :39) and 821,
822, 837 and 838 (:50, :52, :74, :76) are exact for `TheCamera.GetViewMatrix()` at tab depth, and the member would put
them 3 columns to the left
([11-23-1635](2026-11-23-1635-a-reference-accessor-of-a-global-object-leaves-no-inlined-record-so-only-the-columns-shift-shows-it.md)).
So acc gave occlusion.cpp a second file-local body. aud35 (#3963) found that this breaks CONTRIBUTING's rule that an
inline body lives in its class's own .h or .cpp (maintainer, #3045). Sprite.cpp being the only user was what let it
sit there, and that no longer holds. Going back to `m_viewMatrix` would trade a form the columns back for one they
contradict, so aud35 kept the six getter reads, tagged occlusion.cpp's body #3962 (gone since #4054), and made
Camera.h's comment above the declaration name both copies. The body costs 3 symbols in occlusion.cpp's
own stream, and no count-fragile unit compiles occlusion.cpp. #3962 says how to pay it off: the body goes in-class in
Camera.h and both file-local copies go. Camera has no upward count room, so that needs a backed payment. aud37
(#3981) has since tagged Sprite.cpp's copy #3962 too, as #3259's only-user reason no longer
covers it either.

The same audit set a rule for accessor choices with no libGTASA copy of the site. The access level alone doesn't back
one, because libGTASA's DWARF has no friend records. The class's own mobile code does, through inlined-call records,
and so does a DWARF-backed inline of that class using that accessor for that member. Both of acc's PC-only sites have
one of these
([11-21-0401](2026-11-21-0401-dw-at-accessibility-gives-the-access-section-of-a-declaration-nothing-defines.md)).

**What the in-class body costs (ivm, on #3962; no PR).** ivm tried it on main 92e7fa2d1: the body in-class in Camera.h,
both file-local copies dropped. An unused in-class inline still costs its whole body in every unit that reads the
header, whether the unit calls it or not. Turning the declaration (1) into an in-class body (3) moved every count key
after the declaration (Camera.h:786 now) by +2. That held in every fragile unit that reads Camera.h: AEPedSpeech,
carctrl 430050, gangwars, shopping, Camera's four, Init_overlay, EventHandler, PedGroup, TaskAttack, TaskPolice and
train. In Stats 55a780 and ControllerConfig 52fe10 some keys moved +2 and some didn't, and both differed even at
shift 0. crX's cwpredict gave every key's move right, in 23 of 23 functions. The full build was 16 bytes off, all of them in
443de0 (6), 51a740 (4), 52fe10 (3) and 55a780 (3). Sprite.cpp's own copy at 70cdd0 wasn't the obstacle: try-func on
Sprite.cpp and occlusion.cpp gave 0 failed. Camera would need a payment in -2..-14, +45 or +50..+61, and gangwars one in
-2 or +1..+61. Camera.h has nothing unbacked left to take out, Android's extra Camera.h declarations come to about +10,
and the includes only Android's Camera.cpp and ControllerConfig.cpp have are mobile headers, which never pay. So #3962
stays tagged until a backed payment turns up. The measurements are on #3962 and in `~/.cache/gtasa-pc/fm/ivm/`. The
costs of other declarations are in
[11-22-1158](2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md).

**Paid off (cam, #4054).** Camera's count room grew after #4043, and cam spent it here, closing #3962. The body is now
an `inline` definition right after the class in Camera.h, with the declaration kept in the class as Android's is
(Camera.h:786, 1011-1017), and both file-local copies and their tags are gone. That shape costs +3, not the in-class
body's +2, and it keeps gangwars and Stats. ControllerConfig.cpp's split keys were fixed by reading text.h right after
Camera.h (ControllerConfig.cpp:14-17), a plain include order with a comment and no tag. PC's out-of-line copy 70cdd0
still lands among Sprite.cpp's functions. The costs and the include-order payment are in
[11-24-0731](2026-11-24-0731-an-inline-defined-after-its-class-costs-3-where-an-in-class-body-costs-2-and-an-include-move-pays-a-header-change-only-where-the-fragile-units-key-is-a-header-symbol.md).
