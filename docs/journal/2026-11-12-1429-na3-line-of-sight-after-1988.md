# na3: GetIsLineOfSightClear after #1988 (#238)

**Done:** `CPedGeometryAnalyser::GetIsLineOfSightClear(const CPed &, ...)` (5f5a30), still a draft, is back to 16 bytes
off. #1988 put DotProduct's return in parentheses, and after that every dot product in this draft summed its terms
z, y, x against the original's x, y, z (50 bytes). The two `fDot` calls in parentheses of their own give the old 16.

**Measured:** 27 forms (f1/f2, fDot and t's calls each as written, operands swapped, or in parentheses) and 30 with f1
and f2 written out: only the parenthesised fDot gets back to 16; written out is 610+ bytes off.

**Decided:** kept in the draft with a comment, as the parentheses are there for cl and a draft can carry them.

**Next:** drafts whose recorded difference no longer matches what they measure now may have moved with #1988 too:
`CPlayerPed::FindWeaponLockOnTarget` (60dc50) says 125 and measures 129.
