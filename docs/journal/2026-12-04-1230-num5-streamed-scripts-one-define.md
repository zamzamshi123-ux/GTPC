# 2026-12-04: (num5) NUM_STREAMED_SCRIPTS defined once (#4452)

#4991 gave Streaming.h Android's `NUM_STREAMED_SCRIPTS (RESOURCE_ID_LISTS - RESOURCE_ID_SCM)`, while script.h:46 kept
its own invented `NUM_STREAMED_SCRIPTS 82`. Both are 82, but every unit that reads both headers warned C4005.

## Done

- script.h's define is gone; Streaming.h keeps Android's, where Android has it (Android's Streaming.h:28).
- CStreamedScripts::ScriptStructures is sized `[82]`, as Android's script.h:522 writes it, with a comment naming
  `NUM_STREAMED_SCRIPTS`: script.h doesn't include Streaming.h, and a new include there would add symbols to every
  unit that reads script.h.
- script11.cpp, the other user, includes Streaming.h itself.

Same bytes.
