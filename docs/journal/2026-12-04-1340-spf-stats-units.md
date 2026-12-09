# 2026-12-04: the stats' units: feet, kg and stats.html's headings (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** Three SilentPatch fixes of the stats' units and headings (SilentPatch for GTA SA, MIT, by Silent, used with his
permission; the stats.html one contributed there by sndth), rewritten as plain source under `GTA_FIXES`:
"metric-to-imperial conversion constants have been replaced with more accurate ones", "display stats in kg as floats
(they pass a float and intend to display an integer)", and "the GANGS and CRIMES section names are no longer swapped
when exporting stats to stats.html".

**Causes, in our source.**
- `CStats::BuildStatLine` (inlined into `ConstructStatLine` too) shows a `NUMBER_IS_FEET` stat as metres `/ 0.3f`, so
  every distance in feet was 1.6% too long (a foot is 0.3048 m). SilentPatch points the two `fmul`s (`55942F`,
  `55AA96`, the 1.0 US exe's) at 3.280839895.
- `NUMBER_IS_WEIGHT` in metric is `sprintf("%dkgs", inum1 * 0.4536f)`: `%d` given a double, so the stat showed the
  double's low dword, which for a float product is 0 or a multiple of 2^29 (the ports' `GTA_PORT` branch reproduces
  this on purpose, #4670). SilentPatch points the two pushes (`5593E4`, `55A954`) at `"%.0fkg"`.
- `CMenuManager::SaveStatsToFile` writes each category's heading by number: 3 as `FES_GAN` and 4 as `FES_CRI`, but
  `ConstructStatLine`'s category 3 is `StatsCriminalList` and 4 `StatsGangList` (and the stats menu lists `FES_CRI`
  then `FES_GAN`), so stats.html headed the crimes GANGS and the gangs CRIMES. SilentPatch swaps the two pushes
  (`57E023`, `57E02C`).

**The changes.** Under `#if defined(GTA_FIXES)`: feet are metres `/ 0.3048f`; the weight is printed with `%.0f`
(rounded, keeping PC's `kgs`); stats.html's categories 3 and 4 are headed `FES_CRI` and `FES_GAN`. The originals are in
the `#else` branches (the weight's ahead of the ports' `GTA_PORT` branch, which the fix replaces when both are on).

**Next.** #5007's list.
