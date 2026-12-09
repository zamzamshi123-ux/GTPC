# The twin loop sound's Initialise and StopSound

## Done

- `CAETwinLoopSoundEntity::Initialise` (4f28a0) and `CAETwinLoopSoundEntity::StopSound` (4f2930) match as Android
  has them, in `AETwinLoopSoundManager.cpp` (#136). `config/functions.csv` lists them under `AEStreamingDecoder.cpp`,
  whose chunk (#135) was merged without them.
