# 2026-11-11: near-miss Audio and Task drafts

**Done:** went through the 21 closest Audio and Task drafts (report.py's fuzzy score 0.95-0.995) with the parentheses
search, valued-local probes, Android's text and the shared-return forms. Two match, both with brackets round arithmetic
that only feeds one statement:

- `CAEWeatherAudioEntity::UpdateParameters` (505a00, #141): `CMaths::Log10((LightningDuration * 0.75f / 20.0f + 0.25))`.
  Without the brackets cl schedules FadeInMs's integer multiply after the `fyl2x`.
- `CAESmoothFadeThread::RequestFade` (4eeaa0, #130): `volDiff = (finishVolume - currentVol);`. Without them cl stores the
  difference right after the switch's first compare.

**Tried, left:** the other 19 drafts' comments say what was tried, except the two `CTaskComplexSeekEntity::ControlSubTask`
instances (665760, 673540), which the search didn't move and which are compiled in the matching build, so were left alone. `AddAudioEvent` (506800) goes from 20 to
12 bytes with the same brackets as UpdateParameters, and `PlayerControlFighter` (687530) is 16 bytes off with two
valued-local probes (not kept). `CCover::Update` (6997e0) gives the same code for its Magnitude's squares written out in
all six orders. `GetMovieMedia`'s `mov eax, imm32` (4e7990) isn't a crack rewrite.

**Learned:** pg.py's "unwrap" can drop brackets that change precedence (`(a & 0x3FFF) == 0`), and it reports that as an
improvement: check a kept unwrap means the same before taking it. Its byte score also jumps when a variant changes a
function's size, so a draft that's a few instructions off but a different length looks hundreds of bytes away.
