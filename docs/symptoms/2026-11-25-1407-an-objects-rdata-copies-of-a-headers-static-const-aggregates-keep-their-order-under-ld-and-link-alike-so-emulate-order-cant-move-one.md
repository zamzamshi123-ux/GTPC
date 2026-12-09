# An object's `.rdata` copies of a header's static const aggregates keep their order under ld and LINK alike, so `--emulate-order` can't move one

Family: tools

**Symptom:** a readable form that reads a header's `static const` aggregate (a colour table such as
COLMISSIONTORUS) gives the function's code exactly (try-func 0 failed), but build.py fails in `.rdata`: a few bytes
of another function's constants land in each other's places, because the unit's private copies of the header's
aggregates come out in another order. Seen in CTheScripts::AddScriptCheckpoint (4935a0, script9.cpp:569, #4010):
Android's form fails at `.rdata` 85a32f/85a333, the alpha bytes, with the torus copy first.

**Try:** don't look for a link-side fix. hdr (2026-11-25, #4131) found that an object's `.rdata` copies of a header's
static const aggregates come in the reverse of their first reads, and that ld and LINK 7.0 both keep one object's
`.rdata` as one run. `link7.py --emulate-order` reorders sections, not the items inside one. The tagged form gives 0
bytes off under `link7.py --emulate-order --emulate-copies` for the whole file, with 327 of 331 objects' `.rdata` in
place. So a form that reads the aggregates in another order than the original's text did is blocked by data order,
whatever its code, and #4010 stays tagged. pch2 (2026-11-25, no PR) tried the build setting instead: script9.cpp with
an empty `/Yu` or none puts Android's form's `.rdata` bytes (85a320 to 85a334) in the original's order, but three more
script9.cpp functions come out of place (IsEntityWithinSearchLight, IsEntityWithinAnySearchLight,
RenderAllSearchLights, with the tagged text too), so that's a trade, not a fix.

hdr also left a lead for #3258, now a file of its own
([11-25-1543](2026-11-25-1543-a-precompiled-inline-is-expanded-into-a-recursive-caller-where-the-same-body-read-as-text-is-not.md)).
