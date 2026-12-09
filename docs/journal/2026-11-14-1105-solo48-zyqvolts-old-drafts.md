# 2026-11-14: four drafts in files that used to be zyqvolt's, and SetUpConversation (solo48)

## Done

- **4e3a00 `CAEPedSpeechAudioEntity::SetUpConversation`** (16 -> match): the six ped-type ternaries are
  `if (CPedType::IsFemaleType(ped->GetPedType()))` with a store in each arm. The line table's columns (the select at
  the `if`'s condition, the load 23 characters in) give the text; r15c gives the original's rows for it
  ([11-14-1105](../symptoms/2026-11-14-1105-a-ternary-on-an-or-is-stored-early-where-a-tested-bool-keeps-the-jmp.md)).
- **4e7990 `GetMovieMedia`** (1, unchanged): PC only, no DWARF. In scratch compiles a short constant reaches
  `mov eax, imm` only through a register variable. Note added.
- **4e2ee0 `CAEPedAudioEntity::Service`** (5, unchanged): the bike clamp's code is the threaded shape, unlike the other
  four clamps, so their spelling on the speed is worse (11). Note added.
- **70e1c0 `CSprite::Set4Vertices2D`** (7, unchanged): the DWARF's `pv` with `pv++` adds `add eax, 1Ch` the original
  lacks; indexed with the const floats it's the same 54 bytes. Its rows have two no-code lines per vertex (CameraZ is a
  no-op on D3D9). Note added.
- Skipped 6cf1a0 `CTrailer::SetupSuspensionLines`: zsrv's x8g claimed it at 10:29.

## Learned

A missing inline in `locals.py` doesn't rule out a one-line bool helper: clang's selects can take the caller's line, and
the columns show the call.

## Next

Other hand-written `GetPedType() == PEDTYPE_PROSTITUTE || ... == PEDTYPE_CIVFEMALE` tests in src may be IsFemaleType
too (Camera.cpp 4950, TaskBasic.cpp 2023, AEPedSpeechAudioEntity.cpp 1272's GetDefaultPedType form). Those are matched
code, so the asm doesn't need it.
