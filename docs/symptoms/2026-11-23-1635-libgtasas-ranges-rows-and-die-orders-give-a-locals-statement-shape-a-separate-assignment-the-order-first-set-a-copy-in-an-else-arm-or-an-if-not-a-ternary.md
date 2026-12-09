# libGTASA's ranges, rows and DIE orders give a local's statement shape: a separate assignment, the order first set, a copy in an else arm, or an if, not a ternary

Family: locals

**Symptom:** a local is tagged #3818 because the declaration form libGTASA backs (an initialiser, a declaration order,
a block) changed bytes under cl 13 when it was tried. Sometimes only the declaration itself was tried: `SetupLighting`'s
tag had put the product on the declaration line. But the ranges, rows and DIE order also show which statement sets the
local, and where.

**Try:** read the statement's shape off the ranges, rows and DIE order, splice that shape into Android's file with r15c
until the rows and ranges come out exact, and then try it under cl 13. vlt (#3951) did this for #3818's local tags
(rck's `vloc.py`, now in `~/.cache/gtasa-pc/fm/vlt/kit/`). Six tags came off, all with the same bytes. Four rules came
out of it:

- **A row holding only an expression, on a line between a bare declaration and the test, is a separate assignment.**
  In `CAEVehicleAudioEntity::UpdateVehicleEngineSound` (4f56d0), row 3953 has only the sum, the `+` at :33 and the
  `m_fEventVolume` load at :35. Row 3955 is the test, with the compare at :6 and the `SoundPtr` load at :32. `pS` is R1
  from +0x8, and `Volume` is D0 from +0x1c. Bare `CAESound *pS; float Volume;`, then `Volume = VehicleRelativeVolume +
  m_fEventVolume;` on its own line and `pS = ...` inside `if (m_EngineSounds[SoundType].SoundPtr)`, gives those rows
  and ranges (AEVehicleAudioEntity.cpp:3253-3263). The same reading settled two more. In `CEntity::SetupLighting`
  (553dc0), row 1028:24 holds the call alone and 1029:49 the `* 0.5f`, so the product goes in the argument, not on the
  declaration line (Renderer.cpp:409-410). In `CIplStore::EnsureIplsAreInMemory` (4053f0), the area test is at depth 1
  on 1032:5, four lines below the second `FindPlayerPed` (1028:14), so an if/else sets `areaCode` before the test
  (IplStore.cpp:762-770).
- **r15c lists an inlined function's abstract DIE locals in the order they're first set, and its concrete DIE's in the
  reverse order.** In `CAEVehicleAudioEntity::ProcessReverseGear` (4f8df0), `Frequency` and `Volume` are both constant
  from +0xa, and `ReverseSoundID` is a `const_value -1`, so the ranges can't order them. The abstract DIE lists
  `Volume` (5311), `Frequency` (5310) and `ReverseSoundID` (5309). The concrete one lists `ReverseSoundID`,
  `Frequency` and `Volume`. Only bare declarations in decl-line order followed by `Volume = -100.0f; Frequency = 1.0f;
  ReverseSoundID = -1;` give both orders. Android's initialisers give the reverse of each
  (AEVehicleAudioEntity.cpp:4188-4194).
- **A pointer with no location before a test, where `T *p = q;` would give one, was copied in an else arm.** In
  `CRenderer::GetObjectsInFrustum` (554c60), `pMatrix2` (2617) is only R3 over [+0xd0,+0xd0) and [+0x10e,+0x132).
  Android's `RwMatrix *pMatrix2 = pMatrix;` adds [+0xa,+0xd0). A bare declaration, the frame's matrix in the `if
  (pMatrix == NULL)` arm and `else pMatrix2 = pMatrix;` give the ranges exactly (Renderer.cpp:1378-1386).
- **A local whose range is exactly another local's comes from an assignment in an if, not from a `?:`.** In
  `CPlantMgr::_ColEntityCache_Update` (5dc510), `pBaseModelInfo` and `pAtomicModelInfo` are both R6 over
  [+0x224,+0x230), in a block [+0x20a,+0x276) that starts at `SetScanCode`, and `pAtomicModelInfo`'s DIE comes second.
  Android's `?:` gives `pAtomicModelInfo` no location under r15c. The rows confirm the block, because the
  `IsInCurrentArea` and plant tests (779:11, 792:11) are a column deeper than the scan-code test (775:10). The
  `if (... == MI_TYPE_ATOMIC) pAtomicModelInfo = ...;` form landed (PC_PlantsMgr.cpp:428-432). Its else arm and a
  `= NULL` initialiser give the same DWARF and the same bytes, so which of those two the original had is undetermined.
- **A float set in if/else arms, not by `?:` or an initialiser and an `if` (llx, #4013).** `CAnimBlendNode::Update`
  (4d06c0) has `fAlpha` (136) in D0 over [+0xca,+0xd0) and an empty range at +0x12a, inside a block
  (re-read). Our `?:` gave no early range and merged a row to line 0. Android's `float fAlpha = 0.0f;` and
  then an `if` give a const 0 range libGTASA lacks. A bare declaration and `if (pKeyFrame2->m_fDeltaTime != 0.0f)
  fAlpha = ...; else fAlpha = 0.0f;` give the list and the DIE order and bring the row back (AnimBlendNode.cpp:95-100,
  and the same in `UpdateCompressed`, `GetCurrentTranslation` and `GetCurrentTranslationCompressed`), with the same
  bytes.

The tags that stayed had nothing new in their ranges, or their rows give Android's control flow rather than a local's
shape. They are listed in `~/.cache/gtasa-pc/fm/vlt-result.txt`. This goes with
[11-20-1704](2026-11-20-1704-a-stores-place-is-where-its-location-lists-range-starts-so-a-range-starting-at-a-tests-row-puts-it-before-the-test.md)
and
[11-20-1326](2026-11-20-1326-a-one-entry-location-list-picks-between-if-else-init-then-if-and-assign-in-test-forms-with-the-same-rows.md).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
