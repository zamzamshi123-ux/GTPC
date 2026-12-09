# Untried game functions in quiet chunks (nunt)

**Done:** listed the 2737 game functions with no row in `config/matched` (not Unknown or Static initializers), and kept
the units whose chunk issue had no claim, release or PR activity in the six hours before 2026-11-12 00:49 UTC and no open
PR touching the file: 95 of 236. In those, compared every untried function's bytes (relocations masked) with the
functions the objects of the files around it emit, then ran `try-func.py` on each candidate pair. 83 functions match: 75
inline copies accepted from the file whose run they sit in, and eight that needed the source written as Android has it (see
the 0243 symptom): `CBaseModelInfo::Init2dEffects`, `CModelInfo::ReInit2dEffects`, `CDoor::Init`'s copy,
`CMatrix::SetTranslate(const CVector &)`'s copy, `CColPoint::operator=` (a new `ColPoint.cpp`), CAEAudioHardware's
implicit destructor, and `CVehicleAnimGroup::From` and `Set`'s copies.

**Learned:** the remaining untried functions in quiet chunks are mostly copies whose bytes several names share with no
reference to tell them apart (pool getters and setters, `mov eax, ecx; ret`, the Ped.cpp setters ahead of Gangs.cpp,
`_log10f`/`CMaths::Log10`, `_tanf`/`CMaths::Tan`), or copies only a busy file's drafts emit (AESoundManager.cpp's
`Service` draft emits seven CAESound getters at `4eef80`-`4ef090`; left because that chunk was claimed). A placeholder
reference passes try-func's name check, so two same-bytes names need the alias rows of what they reference (0244 symptom).

**Decided:** left anything that needed an invented shape (`CMatrix::Scale(float, float, float)` at `5a2e60`) or a call
nothing in the emitting file makes (`CTaskTimer::AddTime`, Android's `Set(now, t)`, at `65b2f0` in TaskFlee.cpp's run).
Re-tuned the Stats.cpp (#1259) and PedGroup.cpp (#1602) pads for the two new declarations.

**Next:** with AESoundManager.cpp free, take the `#ifdef NONMATCHING` off `CAESoundManager::Service` (and
`GetRelativePlaybackFrequencyWithDoppler`) so the seven getters' copies come out; `5a2e60` needs a natural loop form.
