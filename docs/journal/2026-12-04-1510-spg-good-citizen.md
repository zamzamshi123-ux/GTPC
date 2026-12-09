# 2026-12-04: the Good Citizen Bonus (GTA_FIXES, from SilentPatch, spG, #5007)

**Done.** SilentPatch's "'Good Citizen Bonus' has been re-enabled, alongside a previously unused voice line of cops
thanking CJ for his help" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source
under `GTA_FIXES` in `CCrime::ReportCrime` (Crime.cpp).

**Cause, in our source.** `CCrime::ReportCrime` has a case for `CRIME_HIT_PED` against a ped the police are after, with
the player at no wanted level: a big message (`GOODBOY`), $50, and no crime reported. The test for "the police are after
the ped" is `m_nPedFlags.bBeingChasedByPolice`, which only `CPed`'s constructor touches (clearing it), so the case never
ran. In SA a criminal running from a cop has a `CEventPedToFlee` from that cop as its current event. Also, `GOODBOY`
isn't in the game's text (as SilentPatch notes), so `TheText.Get` would give an empty string, and the cops'
`GOOD_CITIZEN` line (row 113 of `gSpeechContextLookup`, the cops' voices only) is never said.

SilentPatch (1.0 US addresses) calls its own test at `532093` in place of the flag test: the flag, or the victim's
current event being `EVENT_PED_TO_FLEE` from a `PEDTYPE_COP` ped. At `53209F` it replaces the dying/dead test with one
that also needs the flag clear, sets the flag and has the chasing cop say `GOOD_CITIZEN`, and it gives `GOODBOY` a
fallback text, "$50 Good Citizen Bonus!", at `5320C7`.

**The change.** Under `#if defined(GTA_FIXES)` the case is rewritten the same way: a ped counts as fleeing from cops
when its flag is set or its current event is `EVENT_PED_TO_FLEE` from a cop. The bonus is given once per ped, when the
flag isn't set yet and the ped isn't dying or dead: the flag is set, the cop says `GOOD_CITIZEN`, and the big message
(SilentPatch's English text when `GOODBOY` is empty) and the $50 follow. A fleeing ped, or one the bonus was given
for, is never reported as a crime, as before. The original case is in the `#else`; the extra headers are under
`GTA_FIXES` too.

**Next.** spG's items on #5007 are done.
