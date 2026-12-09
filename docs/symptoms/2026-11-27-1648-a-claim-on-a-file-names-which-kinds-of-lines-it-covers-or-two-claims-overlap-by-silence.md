# A claim on a file names which kinds of lines it covers, or two claims overlap by silence

Family: tools

**Symptom:** two claims both reach one file and neither says so, because each named a different *kind* of line.
On #3750, vt1 (7216788339, 11:11Z) named EventHandler.cpp with a scope of anchors, definition order and first
construction, and said nothing about include lines. Six minutes later `inc` (7216894873) claimed `#include` lines
game-wide, leaving out "EventHandler.cpp and script8.cpp **definitions** (vt1)" and promising to ask before touching an
include line there. vt1 then kept EventHandler.cpp's include list (7217925950, "include lines only", 7218144166), `inc`
never answered, and only #4256's file list, which left EventHandler.cpp out, kept the two apart. A coordinator's note
(7219591059, 13:31Z) then called vt1's scope "definitions only" though vt1's #4261 changed only that file's include
lines, and `inc`'s Events.h model was built on the wrong picture until the correction (7221062694, 14:39Z). aud109 found it
(#3750 7221037742): "an overlap in the letter of the two claims, settled only by silence".

**Try:** in every claim that covers a file, name the kinds of lines it will change: include lines, definition order,
member order inside a class, declarations, bodies, comments. Say the kinds you leave alone too, when another live
claim works on that kind game-wide. Later claims in this round did it that way: zsrv's hld "**.cpp definition order
only**" (7221348374), cm10 "**comment-only** ... no code, no order changes" (7223112881), `pad` "adding one line kind,
same files: **member order inside class CPad in src/Game/Core/Pad.h**" (7223630174), and the maintainer's rst "member order inside one class,
.cpp definition order, no include lines" (7223477658). Where two claims touch one file, the second asks on the issue
and waits for an explicit answer; silence isn't one. A coordinator's summary of a claim quotes its kinds rather than
retelling them.
