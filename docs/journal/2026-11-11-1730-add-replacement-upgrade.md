# CVehicle::AddReplacementUpgrade

## Done

- `CVehicle::AddReplacementUpgrade` (6d3830, #22) matches. The double exhaust's offset loads the parent's `pos.x` into a
  local before the extra atomic's matrix is worked out, and multiplies it by -2 in the store.

## Learned

- The original loaded the parent's x, then added 0x10 for the matrix, then multiplied. Android's
  `float xOffset = -2.0f * parent.x;` after the matrix multiplies first. So does every form that keeps the multiply in
  the same statement as the load, or works out the parent's matrix first. With the load alone as a statement before the
  matrix pointer, and the multiply in the store, it comes out as the original (`x * -2.0f` and `-2.0f * x` give the
  same).

## Left

- Nothing for 6d3830.
