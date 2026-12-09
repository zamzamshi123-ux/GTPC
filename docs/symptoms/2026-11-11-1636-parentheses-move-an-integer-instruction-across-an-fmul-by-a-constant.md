# Parentheses move an integer instruction across an `fmul` by a constant

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** the drafts of docs/symptoms/2026-11-11-1230-an-integer-instruction-ahead-of-an-x87-one-isnt-moved-by-pads-or-flags.md:
one integer instruction that the original puts between an `fld` and the `fmul` by a `__real` constant comes after the
`fmul` here, and pads, `/G` flags and the constant's form don't move it.

**Seen:** parentheses that change nothing in C++ moved it in three of them, and matched:

- `CLoadingScreen::GetClockTime` (590280): `float time = (RsTimer() / 1000.0f);` loads `bRealTime` after the `fmul`, as
  the original does. `(RsTimer()) / 1000.0f`, parentheses round `m_PauseTime` or round `bRealTime` don't.
- `CFileLoader::LoadCarGenerator` (537990): `(pFileCarGen->m_r) * 180.0f / PI` puts `mov dl, cl` ahead of the `fmul`.
  So does `((pFileCarGen->m_r) * 180.0f / PI)`, Android's `RADTODEG(x)` macro (TaskJumpFall.cpp, PedIK.cpp) expanded.
  Parentheses round the whole product without the inner pair, or round `m_r * 180.0f`, are 4 to 87 bytes off. FAKEMATCH
  #1735.
- `CEntryExit::GenerateAmbientPeds` (43e8b0): only both of `CreateWaitingCoppers((spawn), ((ms_spawnPoint->spawnrot) *
  PI / 180.0f))` put `mov eax, [ecx]` ahead of the `fmul`. Either pair alone and four `DEGTORAD` forms don't. FAKEMATCH
  #1735.

A local did it in another, with no FAKEMATCH:

- `CVehicle::AddReplacementUpgrade` (6d3830): `float xOffset = RwFrameGetMatrix(pParentFrame)->pos.x;` as its own
  statement, then `RwMatrix *pMatrix = RwFrameGetMatrix(pFrame);`, then `pMatrix->pos.x = xOffset * -2.0f;`, puts the
  matrix's `add eax, 10h` between the `fld` and the `fmul`, as the original has it. With the multiply in the local's
  initialiser it comes after the `fmul` wherever the local goes, and parentheses round the member or round the product
  are 5 and 8 bytes off.

- `CFont::ParseToken` (718f00): `float fRed = color.red * 1.5f;` before `r = CMaths::Min(fRed, 255.0f);` puts the
  `push ecx` that makes room for the float argument ahead of the `fmul`.
- `CFont::GetCharacterSizeFromScript` (719670): `float fWidth = Size[new_font].x[Character]; return (fWidth + edge) *
  scale;` in each arm puts the edge's `movsx` ahead of the width's store.

**Try:** the multiplied value in a local of its own, loaded before the integer code and multiplied after it. Then
parentheses round the initialiser, round the product, round the member that's multiplied and round the other
arguments of the call, alone and together, as in docs/symptoms/2026-11-11-1525-parentheses-round-a-right-hand-side-reschedule-it.md.
Round a quotient they read as ordinary style; round a single member or argument they're a FAKEMATCH.
