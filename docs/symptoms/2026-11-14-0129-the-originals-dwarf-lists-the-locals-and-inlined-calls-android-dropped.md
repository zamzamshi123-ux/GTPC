# The original's DWARF lists the locals and inlined calls Android's text dropped

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a match needs a local, or a call to a small function of the file, that Android's source doesn't have. It
reads like a workaround, so it was tagged: `CShadowCamera::SetCenter` (705590) with `RwV3d *pos = &camMatrix->pos;`
(#1712), the four `CGarage *pGarage = &aGarages[NumGarage];` in garages.cpp (#779), and `IsDummyPointerValid` (532730)
calling `IsDummyPointerValid_NotInWorld` where Android writes the test out with a `bValid` flag (#613).

**Try:** read the original's DWARF, `python3 tools/locals.py lib/armeabi-v7a/libGTASA.so <mangled>` in ../gtasa-android.
It lists every declared local, with its line, even ones with no location (`[no location]`, `[abstract only]`), and every
inlined call with the line it was made from. SetCenter declares `camPos: RwV3d *` on 203, between camMatrix (202) and the
copy (205). ChangeGarageType, DeActivateGarage, ActivateGarage and IsGarageOpen each declare `pGarage: CGarage *`.
IsDummyPointerValid has `_Z30IsDummyPointerValid_NotInWorldP6CDummy` inlined at Dummy.cpp:120. Each tag came off with
that as evidence. The list cuts the other way too. A local the original doesn't declare isn't the original's: none of the
dead locals of #1790, #1270, #1153 or #831, nor the extra locals of #1328 or #1684's matrix local, are there. That
doesn't fix those tags, but it rules out "the original had more locals" as their story.
