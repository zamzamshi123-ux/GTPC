# An empty location list backs a declaration but contradicts a store Android's text adds

Family: locals

**Symptom:** libGTASA's DWARF declares a local our text lacks, with no location at all (no `DW_AT_location`, no
`const_value`), and Android's text has it with a store or an increment, written to make its own compile come out.

**Try:** declare it and leave Android's store out. A local the original wrote has a location over the code after the
store (or a `const_value` if the value never changes,
[11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md)), so an empty list says
nothing was stored that survived. CAERadioTrackManager::UpdateRadioVolumes (4ea010, rsw #3558): `fBassVolume` is
declared with `fRadioVolume` (1391), and Android's `fBassVolume = fRadioVolume;` wasn't taken. Correction (aud5): this
one is NOT a case of this symptom. Its location list isn't empty: its only entry is zero-length, [3a19ca,3a19ca) in D9,
which is fRadioVolume's register there. An r15c splice with Android's store gives a real range [x,x+0x1e) in D9, and
without it there is no location at all, so neither reproduces libGTASA's entry and leaving the store out is
undetermined, not backed. Check with `llvm-dwarfdump` for a `DW_AT_location` before calling a list empty: dwcmp ignores
empty ranges.

```cpp
float fRadioVolume = -4.0f, fBassVolume; // fBassVolume: libGTASA's DWARF declares it here (1391), with no location
```

CFileLoader::ReloadPaths (5b6e10) is the other case: `lineNum` has `const_value` 0 (858), so `int32 lineNum = 0;` went
in, while Android's `lineNum++`, placed for clang's flow graph, wasn't taken. Both kept cl's bytes.
