# The car AI's GetCarToParkAtCoors

## Done

- `CCarAI::GetCarToParkAtCoors` (41d350, #24) matches as Android has it, in `carai.cpp`. `config/functions.csv`
  lists it under `Placeable.cpp`.

## Learned

- Here the distance returned straight from `CMaths::Sqrt` is the original's, though its neighbours want a local for it.
