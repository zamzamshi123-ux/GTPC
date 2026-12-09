# The car AI's GetCarToGoToCoors family

## Done

- `CCarAI::GetCarToGoToCoors` (41ce30), `GetCarToGoToCoorsStraightLine` (41cfb0), `GetCarToGoToCoorsAccurate`
  (41d0e0) and `GetCarToGoToCoorsRacing` (41d210) match, from Android's source, in `carai.cpp` (#24).
  `config/functions.csv` lists them under `Placeable.cpp`.
- Where the PC differs from Android:
  - `GetCarToGoToCoors`'s park cases return the distance themselves, where Android's `break` to the one at the end.
    The original has the distance's code twice.
  - The other three put the distance in a `fDistance` local, then return it.

## Learned

- Returned straight from `CMaths::Sqrt`, the x term's two inlined `GetPosition()`s load in the other order (2 bytes).
  The 31 orders of the sum and its subtractions and the redundant parentheses tried didn't fix it. A local did.
- In `GetCarToGoToCoors` it's the other way round: the plain return is the original's, and the local is 10 bytes off.
