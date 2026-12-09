# 2026-11-09: CAEGlobalWeaponAudioEntity's constructor, destructor and ServiceAmbientGunFire

**Done:** the three functions #121 had left that are this class's: the constructor (`5075b0`), the destructor (`506c50`)
and `ServiceAmbientGunFire` (`4df210`), from Android's source. No FAKEMATCHes, no header changes.

**Learned:**

- Android has the constructor and destructor inline in its header. Here they're out of line (`AudioEngine.cpp`'s
  compiled code calls them), so they're defined in `AEGlobalWeaponAudioEntity.cpp`, with Android's bodies.
- `ServiceAmbientGunFire`'s fog horn fades on PC: after `AE_FOG_HORN_FULL_VOLUME_LENGTH`, cases 2 and 4 take
  `AE_FOG_HORN_VOLUME_DEC` off the horn's emitted volume each frame (Android's block is empty). This build's values are 5000
  ms and 3.3, not Android's 3000 and 0.1 (`unk_8ae5bc`, `unk_8ae5b8`).
- `ServiceAmbientGunFire` is listed in `config/rewritten.csv` as patched at `4dfa53`-`4dfa5d`, but the build's bytes there
  are cl's, so it was accepted.
- The accept wrote a `CMaths::Min` alias that links to the wrong address (symptom of the same time); fixed by hand.

**Left:** `sub_4dfb20` (`CAEBankLoader`'s destructor, by #113's journal), `dummy_4DFB10` and `sub_506cc0`, which I didn't
look at.

**Next:** more chunks.
