# The boats' wake list

## Done

- `CBoat::FillBoatList` (6f2710, #283) matches. It's Android's, with two tests written as the PC's code has them.

## Learned

- The old draft was 0xf0 bytes long, as it had drifted from Android's. Android's as written, with the `memset`, was 5
  bytes off.
- The PC tests the wake count as `m_nNumWakeCoords > 0`, which is `jbe` on the unsigned count, where a plain truth
  test gives `je`.
- The three range tests are `!(fBoatCamDotProd > 100.0f)`, `!(fBoatCamDotProd < -15.0f)` and `!(dist > 6400.0f)`. cl
  compiles them to the original's `je` and `jnp`. Android's `<=` and `>=` give `jp` and `jne`, which differ for NaN.
