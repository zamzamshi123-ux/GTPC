# Near-miss drafts: Renderer, FrontEnd, Effects, Collision, Interiors, Pipes

## Done

- `CColTrianglePlane::Set` (411660): Android's `DecompressTranslationVector` vertices match now that the inline has
  parentheses round each quotient (the old draft avoided it when it cost 96 bytes).
- `FxManager_c::CalcFrustumInfo` (4a9140): parentheses round the square root's products and sum,
  `CMaths::Sqrt(((x * x) + (y * y)))`, give the centre copy's scheduling at the far end of the function.
- `Interior_c::PlaceFurniture` (592aa0) and `PlaceObject` (5934e0): `(-m_box->m_width * 0.5f) + x` keeps the `neg`
  (symptom 2026-11-11-1938); PlaceFurniture also wants parentheses round `trans`'s two arguments. `GetTileCentre` drops
  #759's float locals for the same parentheses.
- `CShadows::StoreRealTimeShadow` (707ca0): the angles in RADTODEG's brackets, `((x) * 180.0f / PI)`, then the dummy
  local could go once the scale was a literal 1.5f instead of a `const float` local.
- Closer: `CEscalator::AddThisOne` (41 to 37, Android's length locals), `CPlantMgr::_ColEntityCache_Update` (506 to 88,
  the quick path as an `if`/`else` gives the original's four pushes up front).

## Learned

- Repeated parentheses: pg2's greedy can wrap the same right-hand side again and again; a count-like effect made
  `(((CMaths::Sqrt(...))))` match CalcFrustumInfo before the natural form was found. When the greedy keeps wrapping one
  site, look for a natural form with the same number of bracket pairs (here inside the argument).
- Helpers in `/home/owner/.cache/gtasa-pc/helpers/nr2/`: `pg3.py` (pg2 plus call arguments and their product terms),
  `pgk.py` (each site wrapped 1..KMAX times, non-greedy), `var2.py`, `probe.py`, `tf.sh`.

## Left

- 7241c0 (2 bytes), 588050 (24), 4a4880 (90 bytes, 3 instructions), 727d60 (33), 7448b0 (38), 70c750 (45),
  5dc510 (88, one register), 717970 (37): comments list what was tried.
- Not worked on beyond a look: 710d50, 585040, 587000, 580e00, 588880, 58a330, 723750, 4165b0, 4c9f90.
