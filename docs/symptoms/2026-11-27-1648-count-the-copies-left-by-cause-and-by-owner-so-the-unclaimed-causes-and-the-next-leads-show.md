# Count the copies left by cause and by owner, so the unclaimed causes and the next leads show

Family: tools

**Symptom:** seq3 (or cpo's seq2) gives one number for the copies out of order, and the per-object lists don't say
which of them a live claim is already working on. With two fleets on #3750 and #3751, a new pass can't tell from the
count where unclaimed work is, or whether a cause is small because it's done or because nobody looked.

**Try:** cen5's census (#3750 7220570932, on 4ec7bfd33): classify each moved copy by cpo's causes and then give each
row the claim that holds its unit or header.

- Count own-anchored: each object's copies against a longest run of its own functions weighted 1000, so a copy moved
  past an own function counts and the own functions stay put (730 copies in 400 moves there, against seq3's 620; say
  which count a number is).
- Causes, in cpo's order: stub (a copy that only follows a 16-byte own stub, found by the original's size), precompiled
  (`pch`), include, hold, template, single virtual, order inside one header, implicit member, vtable group, the rest.
- Owners from the claim comments read up to the census's time (`own.py`): live, done (a PR), or unclaimed. On
  4ec7bfd33 that gave stub 195 (stb2 live 139), precompiled 143 unclaimed, include 135 (inc live 89), holds 105
  unclaimed, templates 39, and the small unclaimed ones (single virtuals 19, in-header 23, implicit 22, vtable groups 9).
- A per-object matrix (copies by cause) for picking units.

That census is what sent round 12's passes where they went: hld to the 105 holds (#4266), sml to the small causes
(#4267), ehs to its one new lead, EventHandler's 33 copies beside the 4b8760 stub
([11-27-1648](2026-11-27-1648-a-stubs-identity-and-use-can-come-from-both-binaries-literals-and-eventhandlers-4b8760-is-getmaxbloodpoolradius-held-by-a-three-part-rdata-knot.md)),
and pco to the precompiled copies (#4271, merged 16:49Z). The maintainer's cpo2 census (#3751 7222686633, on abcba6356, 694
copies; [its entry](../journal/2026-11-27-1630-cpo2-census-of-the-694-copies-by-todays-rules-and-three-backed-moves.md))
does the same with today's rules and a holder per row, and is the one to update. A kit bug for anyone reusing cpo's
`cen.py`: it misparses free functions (`?f@@Y...`) and free operators (`??H@Y...`); cen5's `cen5.py` wraps a fix
(zsrv's scratch `fm/cen5/kit`).
