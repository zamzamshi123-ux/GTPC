# A value written in both arms counts its frame references twice

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the code is the original's, but the 4-byte slots pack in another order (`frame-model.py original`):
variables that are read in a shared computation ahead of an `if (n & 1) v = 1 - v;` have one reference too few to come
ahead of others of the same size.

**Try:** write the computation in both arms of an if/else (`if (n & 1) v = E; else v = 1.0f - E;`). cl's jump
optimiser hoists the shared E ahead of the test and leaves one copy, so the code doesn't change, but the frame list
counts references before that, so each variable read in E gets one more. sub_5d8590 (CustomCarEnvMapPipeline.cpp):
36 bytes to 8, every slot the original's (the four sector numbers went from 2 to 3 references, MapPos from 11 to 13).
