# A `??_G` that waits comes out at the end of pass 1, ahead of the held functions, so own functions after it in the original were held

Family: calls

**Symptom:** a class's `??_G` (scalar deleting destructor) comes out after every own function of its unit in ours, while
the original has it between two own functions: AudioFileQT.obj's 4e7c50 ahead of loadQuickTime and Initialise,
AEWMADecoder.obj's 502c40 ahead of Initialise and Func502ee0, AEStaticChannel_PC.obj's 4f1020 ahead of SynchPlayback
and Service. The own functions are in the original's order in both, so `link7.py --compare` doesn't see it; seq2 counts
the `??_G` as one copy out of order.

**Try:** read the `??_G`'s place as the boundary between cl 13's first pass and the held functions (cpx's black boxes
on the real cl 13, `/O2 /Gy /GX /MT /J`, scratch `cpx/t/w2-w4.cpp`, `v1.cpp`, `v2.cpp`):
- With the constructor first and an out-of-line destructor defined after it, `??_G` calls a function defined after the
  vtable's first store, so it waits to the end of pass 1. Held functions (those that call a function defined after
  them, or a precompiled inline past their offset, docs/symptoms/2026-11-25-1428-*) come after it: w2 gives
  `C(), ~C(), GetX, Last, ??_G, Init` when Init calls GetX defined after it. An own function after `??_G` in the
  original was therefore held, and the cause can be read from what it calls:
  - **AudioFileQT** (PC only): loadQuickTime calls StartQuickTime and Initialise calls GetMovieMedia and
    GetSoundDescription, all defined later in the original. Defined after the destructor, ahead of their callees, both
    wait, and the `??_G` comes out at 4e7c50 with the same bytes (AudioFileQT.cpp, #3751 cpx). The prototypes that order
    needs are file-local.
  - **AEStaticChannel_PC**: SynchPlayback and Service are the unit's only CTimer::GetTimeInMilliseconds users and call
    nothing defined later, so they wait on the precompiled Timer.h inline: in the original's `.pch` it sat past their
    offsets (docs/symptoms/2026-11-25-1428-*), a lower bound for the precompiled header's order, not a source change.
  - **AEWMADecoder**: Initialise would wait if defined ahead of GetAudioStreamNumber, but Func502ee0 (`ret 8`, nothing
    refers to it) comes after it, and an empty function can't wait; defined last it comes out ahead of `??_G` and the
    move puts an own function out of place. So Func502ee0 isn't a plain function of this unit (stb2's stub), and the
    move waits on its identity.
- **The anchor is the first-defined vtable store, even when it waits.** With the destructor defined first it's the
  anchor, and `??_G` comes right after it (v1: `~C, ??_G, Init, cb, Last, C()`). With the constructor defined first and
  waiting, because it takes the address of a callback defined after it, the destructor comes out first but `??_G`
  still follows the constructor, at the end (v2: `~C, Init, cb, Last, C(), ??_G`). That's AEVorbisDecoder.obj's
  original (the destructor at 5023f0, the constructor at 5026b0, `??_G` at 502700): its constructor stores the four
  vorbisfile callbacks, defined after it. Moved first with their prototypes, the object is in the original's order with
  the same bytes (AEVorbisDecoder.cpp, #3751 cpx). An `inline` destructor (stb2's candidate) comes out after `??_G`
  instead, as a copy, not first.
