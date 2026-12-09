# 2026-11-06: AEDoorAudioEntity

**Done:** `Reset`, both `AddAudioEvent`s and `UpdateParameters` match. `PlayDoorSound` is a draft.

**Learned:** both garage calls of `AddAudioEvent` are inlined into `UpdateParameters`, which needed an if chain, where Android has a
`switch`. `AddAudioEvent` passes `AudioEvent` on, where Android has the literal.

**Decided:** the constructor, the destructor and the small functions around 447030 stay in asm. The first two are inlines emitted
elsewhere, and the rest read fields that aren't this class's.

**Next:** `PlayDoorSound`'s comment says what differs.
