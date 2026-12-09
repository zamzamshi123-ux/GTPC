# 2026-11-06: CAEStreamingDecoder

**Done:** the constructor, destructor and deleting destructor of `Game/Audio/AEStreamingDecoder.cpp` (#135) match, the first
class with a vtable.

**Learned:** the vtable check caught a difference a byte comparison couldn't: Android's extra virtual `GetHeader` (see
`docs/symptoms/`).

**Decided:** `sub_4f28a0` and `sub_4F2930` stay in asm, and #135 stays open, as they don't look like this class. They use
offsets `0x7C` to `0xA4` and two `CAESound`s, and sit next to `CAETwinLoopSoundEntity`'s code, which is likely where they
belong, though that's unconfirmed.

**Next:** more chunks.
