# 2026-11-18: #2678, the bike's ratio is the air noise's normalise

**Done:** `CAEPedAudioEntity::Service` (4e2ee0). The bike's `fRatio = (fForwardSpeed - 0.0f);` becomes
`(fForwardSpeed - 0.0f) / (1.0f - 0.0f)`, which still matches. The air noise further down normalises the same way,
`(fRatio - unk_8ae69c) / unk_b613cc`, and `unk_b613cc` is initialised as `1.0f - unk_8ae69c`. So the bike's form is the
same `(x - min) / (max - min)` with literal bounds 0.0 and 1.0. cl folds the divide by `(1.0 - 0.0)` and keeps the
`fldz; fsub` (Steam's 4edce0 has it too). The FAKEMATCH tag stays for the four hand-spelled clamps.

**Learned:**
- A float `x - 0.0f` survives cl 13's folding, but `+ 0.0f`, `* 1.0f` and `/ 1.0f` on their own don't. Each of those
  leaves the speed in st(0) (32 bytes off). Once the `- 0.0f` is there, a following `/ 1.0f`, `/ 1`, `* 1.0f` or
  `/ (1.0f - 0.0f)` folds away and matches.
- These clamp spellings don't match (the four sites, with the bike unchanged): Android's `MAX(MIN(x, 1.0f), 0.0f)`
  (463 bytes); `MAX(0.0f, MIN(1.0f, x))` (335, both edges threaded); CLAMP as `MAX(lo, MIN(hi, x))` (335); every pairing
  of `CMaths::Min`/`Max` with the macros (415-526); `CMaths::Clamp` (375); MIN/MAX with swapped operands or with
  `<=`/`>=` (66-463); `1.0f >= x` in place of `!(1.0f < x)` (9-15, a different jcc); and a MIN macro written
  `!((a) < (b)) ? (b) : (a)` (3, the first jnp lands on the retest as before).

**Next:** the clamp macro still needs the original's spelling. The logging compiler's `thread` lines (symptom
2026-11-15-2040) are where to look for a form, other than the `!` trick, that gives the first MIN the inverse
condition when it sits inside MAX's compare.
