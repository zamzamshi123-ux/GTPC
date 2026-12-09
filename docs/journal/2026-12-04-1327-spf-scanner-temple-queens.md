# 2026-12-04: the police scanner names Temple and Queens right (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "Temple and Queens are now correctly called on the police scanner" (SilentPatch for GTA SA, MIT,
by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CAEPoliceScannerAudioEntity`'s zone table `gszCrimeAreaNameLookup` (AEPoliceScannerAudioEntity.cpp).

**Cause, in our source.** `AddAudioEvent` names the crime's area by walking `gszCrimeAreaNameLookup` for the first
entry with the zone's text label and a sound (`gnCrimeAreaSoundLookup` not -1). The area sounds of
`SND_BANK_SCRIPT_SCANNER_AREAS` follow the areas' names alphabetically (Aldea Malvada, Angel Pine, Arco del Oeste...).
Entry 113, whose sound (115) lies between Prickle Pine's and Randolph Industrial Estate's, which is Queens, has the
label `????`, which no zone has. Queens's zones (label `WESTP`, around -2500, 300 in San Fierro, `data/info.zon`) only
match entry 170, which has no sound, so Queens was never named. Temple's zones (label `SUN`, around 1100, -1000 in Los
Santos) match the first of two `SUN` entries (134, sound 137), one before Temple's own (135, sound 138), so Temple was
called by another area's name. SilentPatch writes `WESTP` into entry 113 and `????` into entry 134 at run time
(`8*113` and `8*134` into the table that `4E72D4` points at, the 1.0 US exe's).

**The change.** Under `#if defined(GTA_FIXES)` the table's two rows have `WESTP` at 113 and `????` at 134; the
original rows are in the `#else`.

**Next.** #5007's list.
